"""GitHub Actions içinde güncel uygulama paketini hazırlar."""
import csv
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import arastirma as ar
import superloto as sl


def rows(name):
    with (ROOT / name).open(encoding="utf8") as f:
        return list(csv.reader(f))


def calendar(day):
    slots = sl.gezegen_saatleri(day)
    return dict(date=str(day), sky=ar.gok(day, dt.time(21, 30)),
                hours=[[s["bas"].strftime("%H:%M"), s["bit"].strftime("%H:%M"),
                        s["gezegen"]] for s in slots])


def main():
    history = list(sl.csv_oku().values())
    last = history[-1]
    day = sl.sonraki_cekilis(last["tarih"])
    path = ROOT / "arastirma/sanal" / f'{last["no"]+1}.json'
    models = {}
    if path.exists():
        data = json.loads(path.read_text())
        if data["tarih"] == str(day):
            models = data["sanal"]
            for ks in models.values():
                ar.isabet(ks, [])
    stats = {}
    for source in ("gecmis", "ileri"):
        totals = {}
        for row in rows(f"arastirma/{source}.csv")[1:]:
            totals.setdefault(row[2], Counter())[int(row[3])] += 1
        stats[source] = [[name, sum(v.values()), sum(n for k,n in v.items() if k>=3),
                          sum(n for k,n in v.items() if k>=4)] for name,v in totals.items()]
    dates = []
    for _ in range(32):
        dates.append(calendar(day))
        day = sl.sonraki_cekilis(str(day))
    out = dict(schema=1, version=1, astro=rows("arastirma/astroloji.csv")[1:], draws=[[c["no"], c["tarih"], *c["toplar"]] for c in history],
               models=models, dates=dates, stats=stats, rules=rows("kural_karnesi.csv"),
               cycles=rows("dongu_karnesi.csv"), windows=rows("pencere_analizi.csv"),
               lists=rows("pencere_listeleri.csv"), monte=rows("arastirma/monte.csv"),
               filters=rows("arastirma/filtre.csv"), differences=rows("arastirma/fark.csv"))
    (ROOT/"android/assets/data.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",",":")))


if __name__ == "__main__":
    main()
