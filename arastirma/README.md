# Süper Loto · Sanal analiz

Son veri **#999 · 2026-12-17**

## Çekilişten önce kaydedilen denemeler

[#1000 için sanal kayıt](sanal/1000.json)

Henüz sonuçlanmış kayıt yok.

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 799 | 761 | 87 | 5 | 0 | 0 | 92 (%11.51) | 9.48–13.91 | +0.00 | 7990 birim |
| Tüm kurallar (vekil) | 799 | 770 | 69 | 2 | 0 | 0 | 71 (%8.89) | 7.10–11.06 | -2.63 | 7990 birim |
| Taklitçi (vekil) | 799 | 755 | 76 | 2 | 0 | 0 | 78 (%9.76) | 7.89–12.02 | -1.75 | 7990 birim |
| Döngü | 799 | 766 | 72 | 4 | 0 | 0 | 76 (%9.51) | 7.67–11.74 | -2.00 | 7990 birim |
| Frekans | 799 | 795 | 80 | 2 | 0 | 0 | 82 (%10.26) | 8.35–12.56 | -1.25 | 7990 birim |
| Astroloji | 799 | 738 | 79 | 6 | 0 | 0 | 85 (%10.64) | 8.69–12.97 | -0.88 | 7990 birim |
| Model ortalaması | 799 | 775 | 73 | 3 | 0 | 0 | 75 (%9.39) | 7.55–11.61 | -2.13 | 7990 birim |
| Kapsama | 799 | 773 | 78 | 3 | 0 | 0 | 81 (%10.14) | 8.23–12.42 | -1.38 | 7990 birim |
| Lojistik | 799 | 774 | 81 | 1 | 0 | 0 | 82 (%10.26) | 8.35–12.56 | -1.25 | 7990 birim |
| Bayes | 799 | 738 | 85 | 5 | 0 | 0 | 90 (%11.26) | 9.25–13.64 | -0.25 | 7990 birim |
| Orman | 799 | 765 | 88 | 4 | 0 | 0 | 92 (%11.51) | 9.48–13.91 | +0.00 | 7990 birim |
| XGBoost | 799 | 721 | 93 | 2 | 0 | 0 | 95 (%11.89) | 9.83–14.32 | +0.38 | 7990 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090039, Orman 0.090093, XGBoost 0.090207.
- #986 sonrası 13 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 94.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
