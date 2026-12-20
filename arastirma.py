"""Sanal Süper Loto deneyleri. Gerçek kupon dosyalarını değiştirmez."""
import argparse
import csv
import datetime as dt
import json
import math
import random
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import ephem
import numpy as np
from scipy.stats import binomtest
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from threadpoolctl import threadpool_limits
from xgboost import XGBClassifier

import superloto as sl

SAYILAR = list(range(1, 61))
PENCERE = (10, 25, 50, 100, 250)
MODELLER = ("Lojistik", "Bayes", "Orman", "XGBoost")
BURC = "Koç Boğa İkizler Yengeç Aslan Başak Terazi Akrep Yay Oğlak Kova Balık".split()
FAZ = "Yeniay Hilal İlkdördün Büyüyen Dolunay Küçülen Sondördün Balsamik".split()
DIZIN = Path(__file__).parent / "arastirma"


def yaz(yol, baslik, satirlar):
    with yol.open("w", newline="", encoding="utf8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(baslik)
        w.writerows(satirlar)


def gok(gun, saat):
    an = dt.datetime.combine(gun, saat)
    zaman = ephem.Date(an - dt.timedelta(hours=3))

    def boylam(cisim):
        return math.degrees(ephem.Ecliptic(cisim(zaman), epoch=zaman).lon) % 360

    ay, gunes, ven, jup = map(boylam, (ephem.Moon, ephem.Sun, ephem.Venus, ephem.Jupiter))
    saatler = sl.gezegen_saatleri(gun - dt.timedelta(days=1)) + sl.gezegen_saatleri(gun)
    yonetici = next(s["gezegen"] for s in saatler if s["bas"] <= an < s["bit"])
    fark = abs((ven - jup + 180) % 360 - 180)
    aci = next((ad for derece, ad in [(0, "Kavuşum"), (120, "Üçgen"), (180, "Karşıt")]
                if abs(derece - fark) <= 6), "Diğer")
    return {"Faz": FAZ[int(((ay - gunes + 22.5) % 360) // 45)],
            "Ay": BURC[int(ay // 30)], "Venüs": BURC[int(ven // 30)],
            "Jüpiter": BURC[int(jup // 30)], "Venüs-Jüpiter": aci,
            "Gün": sl.GUN_YONETICISI[gun.weekday()], "Saat": yonetici,
            "Tarih kökü": str(1 + (int(gun.strftime("%Y%m%d")) - 1) % 9)}


def ozellikler(y):
    # i satırı yalnızca [0, i) aralığını içerir. Son satır gelecek çekiliştir.
    toplam = np.vstack((np.zeros(60), y.cumsum(axis=0)))
    i = np.arange(len(toplam))
    return np.stack([(toplam - toplam[np.maximum(i - w, 0)]) /
                     np.minimum(i, w).clip(1)[:, None] for w in (*PENCERE, len(y))], axis=2)


def tahminler(x, y, bas=200):
    # Her 25 çekilişte sıfırdan eğit. Son blok uzadığında eski eğitim sınırı değişmez.
    sonuc = np.empty((4, len(x) - bas, 60))
    for i in range(bas, len(x), 25):
        modeller = [LogisticRegression(), GaussianNB(),
                    RandomForestClassifier(n_estimators=20, max_depth=5, random_state=42),
                    XGBClassifier(n_estimators=20, max_depth=3, n_jobs=1, random_state=42)]
        a = x[25:i].reshape(-1, x.shape[-1])
        b = y[25:i].ravel()
        test = x[i:i+25].reshape(-1, x.shape[-1])
        for k, model in enumerate(modeller):
            model.fit(a, b)
            sonuc[k, i-bas:i-bas+25] = model.predict_proba(test)[:, 1].reshape(-1, 60)
    return sonuc


def bol(sira):
    return [tuple(sorted(sira[i:i+6])) for i in range(0, 60, 6)]


def gruplar(kolonlar, boy):
    return {g for k in kolonlar for g in combinations(k, boy)}


def tam(gecmis, tohum, kuralli):
    an = sl.numara_analizi(gecmis) if kuralli else None
    return [tuple(k) for k in sl.taklit_uret(gecmis, tohum=tohum, an=an)["kolonlar"]]


def hizli(gecmis, rng, eksik, kuralli):
    # Hızlı vekil: bir geçmiş çekilişin onluk dağılımını kopyala, kalanını karıştır.
    aday = []
    son = set(gecmis[-1]["toplar"])
    for _ in range(32 if kuralli else 1):
        havuz = [list(range(i, i+10)) for i in range(1, 61, 10)]
        for grup in havuz:
            rng.shuffle(grup)
        sablon = rng.choice(gecmis[-156:] if rng.random() < .7 else gecmis[:-156])
        ilk = [havuz[(t-1)//10].pop() for t in sablon["toplar"]]
        kalan = sum(havuz, [])
        rng.shuffle(kalan)
        if kuralli:
            kalan.sort(key=lambda t: t not in eksik)
        kolon = bol(ilk + kalan)
        if not kuralli:
            return kolon
        ceza = sum(sl.kemik_ceza(k, son) for k in kolon)
        aday.append((ceza, kolon))
        if not ceza:
            break
    return min(aday)[1]


def uret(gecmis, x, olasilik, astro, eski, kesin=False):
    no = gecmis[-1]["no"] + 1
    rng = random.Random(no)
    eksik = set(sl.donguler(gecmis, capa=1)[-1]["eksik"])
    sira = rng.sample(SAYILAR, 60)
    kupon = {"Rastgele": bol(sira)}
    for ad, k in [("Tüm kurallar", True), ("Taklitçi", False)]:
        if kesin:
            kupon[ad] = tam(gecmis, no, k)
        else:
            kupon[ad + " (vekil)"] = hizli(gecmis, random.Random(no), eksik, k)
    kupon["Döngü"] = bol(sorted(sira, key=lambda n: n not in eksik))
    for ad, puan in [("Frekans", x.mean(axis=1)), ("Astroloji", astro),
                     ("Model ortalaması", olasilik.mean(axis=0)), *zip(MODELLER, olasilik)]:
        kupon[ad] = bol(sorted(sira, key=lambda n: -puan[n-1]))
    def tekrar(ks):
        return sum(eski[g] for g in gruplar(ks, 2))
    kupon["Kapsama"] = min((bol(rng.sample(SAYILAR, 60)) for _ in range(32)), key=tekrar)
    return kupon


def monte(n, filtre=None):
    # Rastgele permütasyonun ilk altı elemanı. Sabit 10 ayrık kolon eşdeğerdir.
    rng = np.random.default_rng(42)
    onceki = np.random.default_rng(43)
    say = np.zeros(7, dtype=int)
    for i in range(0, n, 10000):
        b = min(n-i, 10000)
        top = rng.random((b, 60)).argpartition(5, axis=1)[:, :6]
        if filtre is not None:
            # Her filtre için kaç çekilişin elendiğini ve tek başına elediği sayıyı ölç.
            t = top + 1
            onluk = np.sort(top // 10, axis=1)
            hane = np.sort(t % 10, axis=1)
            alt, ust = sl.KEMIK["toplam"]
            ihlal = {
                "Tek": np.isin((t % 2).sum(axis=1), (0, 6)),
                "Düşük": np.isin((t <= 30).sum(axis=1), (0, 6)),
                "Onluk": (onluk[:, 3:] == onluk[:, :-3]).any(axis=1),
                "Son hane": (hane[:, 2:] == hane[:, :-2]).any(axis=1),
                "Toplam": (t.sum(axis=1) < alt) | (t.sum(axis=1) > ust),
                "Ardışık": (np.diff(np.sort(t, axis=1)) == 1).sum(axis=1) > 2,
                "Tekrar": onceki.hypergeometric(6, 54, 6, size=b) > sl.KEMIK["tekrar"],
            }
            toplam = sum(ihlal.values())
            for ad, maske in ihlal.items():
                filtre[ad][0] += int(maske.sum())
                filtre[ad][1] += int((maske & (toplam == 1)).sum())
        adet = np.bincount((top//6 + 10*np.arange(b)[:, None]).ravel(), minlength=10*b)
        say += np.bincount(adet.reshape(b, 10).max(axis=1), minlength=7)
    return say


def isabet(ks, toplar):
    if sorted(t for k in ks for t in k) != SAYILAR or len(ks) != 10 or any(len(k)!=6 for k in ks):
        raise ValueError("Hatalı sanal kupon")
    return Counter(len(set(k) & set(toplar)) for k in ks)


def eslesme(kayit):
    """Aynı tarihteki 3+ sonuçları için çift yönlü kesin McNemar testi."""
    referans = kayit["Rastgele"]
    for ad, seri in kayit.items():
        if ad == "Rastgele":
            continue
        fark = Counter(int(max(a) >= 3) - int(max(b) >= 3)
                       for a, b in zip(seri, referans, strict=True))
        n = fark[1] + fark[-1]
        p = binomtest(fark[1], n).pvalue if n else 1.
        yield [ad, fark[1], fark[-1], round(p, 6), round(min(1., p*(len(kayit)-1)), 6)]


def tablo(kayit, fiyat):
    if not kayit:
        return ["Henüz sonuçlanmış kayıt yok."]
    sat = ["| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for ad in sorted(kayit, key=lambda ad: ad in MODELLER):
        seri = kayit[ad]
        n = len(seri)
        toplam = sum(seri, Counter())
        adet = sum(max(c) >= 3 for c in seri)
        ga = binomtest(adet, n).proportion_ci(method="wilson")
        fark = adet/n - sum(max(c) >= 3 for c in kayit["Rastgele"])/len(kayit["Rastgele"])
        maliyet = f"{10*n*fiyat:.2f} TL" if fiyat else f"{10*n} birim"
        sat.append(f"| {ad} | {n} | " + " | ".join(str(toplam[j]) for j in range(2, 7))
                   + f" | {adet} (%{100*adet/n:.2f}) | {100*ga.low:.2f}–{100*ga.high:.2f} "
                   + f"| {100*fark:+.2f} | {maliyet} |")
    return sat


def arsiv(a, yol):
    with (Path(__file__).parent / "arsiv/kolon_analizi.csv").open() as f:
        kolonlar = [set(map(int, r["kolon"].split("-"))) for r in csv.DictReader(f)]
    sat = []
    for c in a[986:]:
        s = Counter(len(k.intersection(c["toplar"])) for k in kolonlar)
        sat.append([c["no"], *[s[j] for j in range(7)]])
    yaz(yol/"arsiv.csv", ["no", *range(7)], sat)
    return f"#986 sonrası {len(sat)} çekilişte {len(kolonlar)} eski kolonun 4+ eşleşme sayısı {sum(sum(r[5:]) for r in sat)}."


def kaydet(yol, no, tarih, kupon, an):
    dosya = yol / f"{no}.json"
    if dosya.exists() or an.date() > tarih or (an.date() == tarih and an.time() >= sl.SATIS_KAPANIS):
        return
    for ks in kupon.values():
        isabet(ks, [])
    with dosya.open("x") as f:
        json.dump(dict(no=no, tarih=str(tarih), olusturma=an.isoformat(), sanal=kupon),
                  f, ensure_ascii=False, indent=1)


def ileri(yol, a):
    kayit = defaultdict(list)
    sat = []
    for f in sorted(yol.glob("*.json"), key=lambda p: int(p.stem)):
        r = json.loads(f.read_text())
        i = r["no"] - 1
        an = dt.datetime.fromisoformat(r["olusturma"])
        if i < 0 or str(i+1) != f.stem or an >= dt.datetime.combine(
                dt.date.fromisoformat(r["tarih"]), sl.SATIS_KAPANIS, tzinfo=an.tzinfo):
            raise ValueError(f"Geçersiz sanal kayıt {f}")
        if i >= len(a) or r["tarih"] != a[i]["tarih"]:
            continue
        for ad, ks in r["sanal"].items():
            c = isabet(ks, a[i]["toplar"])
            kayit[ad].append(c)
            sat.append([i+1, r["olusturma"], ad, max(c), *[c[j] for j in range(2, 7)]])
    yaz(yol.parent/"ileri.csv", ["no", "olusturma_TR", "yontem", "en_iyi", *range(2, 7)], sat)
    return kayit


def calistir(a, yol, saat, fiyat, kesin, canli):
    if saat.tzinfo is not None or (fiyat is not None and (fiyat <= 0 or not math.isfinite(fiyat))):
        raise ValueError("Yerel saat ve pozitif birim fiyat kullanın")
    if len(a) <= 200:
        raise ValueError("En az 201 çekiliş gerekli")
    for i, c in enumerate(a):
        if (c["no"] != i+1 or len(set(c["toplar"])) != 6 or not set(c["toplar"]) <= set(SAYILAR)
                or (i and c["tarih"] <= a[i-1]["tarih"])):
            raise ValueError(f"Çekiliş verisi geçersiz #{i+1}")
    depo = yol/"sanal"
    depo.mkdir(parents=True, exist_ok=True)
    y = np.zeros((len(a), 60), dtype=int)
    for i, c in enumerate(a):
        y[i, np.array(c["toplar"])-1] = 1
    x = ozellikler(y)
    with threadpool_limits(limits=1):
        p = tahminler(x, y)
    yaz(yol/"frekans.csv", ["sayi", *PENCERE, "tum"],
        ([j+1, *np.round(row, 6)] for j, row in enumerate(x[-1])))
    son = sl.sonraki_cekilis(a[-1]["tarih"])
    sinif = defaultdict(lambda: np.zeros(60, dtype=int))
    etiket, sonuc, kapsam = [], [], []
    kayit = defaultdict(list)
    gecmis = defaultdict(Counter)
    for i in range(len(a)+1):
        gun = dt.date.fromisoformat(a[i]["tarih"]) if i < len(a) else son
        g = gok(gun, saat)
        g["No kökü"] = str(i % 9 + 1)
        if i >= 200:
            astro = sum((sinif[k]+1)/(sinif[k].sum()/6+10) for k in g.items())
            if i == len(a) and (not canli or (depo/f"{i+1}.json").exists()):
                break
            kupon = uret(a[:i], x[i], p[:, i-200], astro, gecmis["Kapsama"], kesin or i == len(a))
            if i == len(a):
                kaydet(depo, i+1, son, kupon, dt.datetime.now(dt.timezone(dt.timedelta(hours=3))))
                break
            for ad, ks in kupon.items():
                say = isabet(ks, a[i]["toplar"])
                kayit[ad].append(say)
                sonuc.append([i+1, gun, ad, max(say), *[say[j] for j in range(2, 7)]])
                tekrar = []
                for boy in (2, 3, 6):
                    parca = gruplar(ks, boy)
                    tekrar.append(sum(t in gecmis[ad] for t in parca))
                    gecmis[ad].update(parca)
                kapsam.append([i+1, ad, *tekrar])
        etiket.append([i+1, gun, *g.values()])
        for k in g.items():
            sinif[k] += y[i]
    yaz(yol/"gecmis.csv", ["no","tarih","yontem","en_iyi",*range(2,7)], sonuc)
    yaz(yol/"kapsama.csv", ["no","yontem","eski_ikili","eski_uclu","eski_kolon"], kapsam)
    yaz(yol/"gok.csv", ["no","tarih",*g], etiket)
    yaz(yol/"astroloji.csv", ["ozellik","grup","cekilis",*SAYILAR],
        ([*k, int(v.sum()/6), *v] for k,v in sorted(sinif.items()) if v.sum()))
    yaz(yol/"fark.csv", ["yontem", "yalniz_yontem", "yalniz_rastgele", "p", "bonferroni_p"],
        eslesme(kayit))
    ileri_kayit = ileri(depo, a)
    filtre = defaultdict(lambda: [0, 0])
    mc = monte(1_000_000, filtre)
    yaz(yol/"filtre.csv", ["kural", "elenen", "yalniz_bu_kural"],
        ([ad, *sat] for ad, sat in filtre.items()))
    yaz(yol/"monte.csv", ["en_iyi","adet"], enumerate(mc))
    brier = np.mean((p[:, :-1] - y[200:])**2, axis=(1,2))
    rapor = ["# Süper Loto · Sanal analiz", "", f"Son veri **#{len(a)} · {a[-1]['tarih']}**",
             "", "## Çekilişten önce kaydedilen denemeler", "",
             (f"[#{len(a)+1} için sanal kayıt](sanal/{len(a)+1}.json)" if
              (depo/f"{len(a)+1}.json").exists() else "Sıradaki çekiliş için kayıt yok."), "",
             *tablo(ileri_kayit, fiyat), "", "## Geçmiş simülasyonu", "",
             "İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.",
             "Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.",
             "Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.",
             "", *tablo(kayit, fiyat), "", "## Kontroller", "",
             f"- Bir milyon rastgele çekilişte 3+ oranı %{mc[3:].sum()/10000:.3f}.",
             "- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) " +
             ", ".join(f"{ad} {v:.6f}" for ad,v in zip(MODELLER,brier)) + ".",
             "- " + arsiv(a, yol),
             f"- Türkiye saatiyle oyun {sl.SATIS_KAPANIS:%H:%M} itibarıyla kapanır. Analizde kullanılan çekiliş saati {saat:%H:%M}. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.",
             "- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.",
             "", "[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)"]
    (yol/"README.md").write_text("\n".join(rapor)+"\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--saat", type=dt.time.fromisoformat, default="21:30")
    ap.add_argument("--fiyat", type=float)
    ap.add_argument("--tam", action="store_true")
    ap.add_argument("--kaydet", action="store_true")
    args = ap.parse_args()
    calistir(list(sl.csv_oku().values()), DIZIN, args.saat, args.fiyat, args.tam, args.kaydet)
