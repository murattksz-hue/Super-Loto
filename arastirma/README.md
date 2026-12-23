# Süper Loto · Sanal analiz

Son veri **#1001 · 2026-12-22**

## Çekilişten önce kaydedilen denemeler

[#1002 için sanal kayıt](sanal/1002.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 2 | 1 | 1 | 0 | 0 | 0 | 1 (%50.00) | 9.45–90.55 | +0.00 | 20 birim |
| Tüm kurallar | 2 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Taklitçi | 2 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Döngü | 2 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Frekans | 2 | 1 | 1 | 0 | 0 | 0 | 1 (%50.00) | 9.45–90.55 | +0.00 | 20 birim |
| Astroloji | 2 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Model ortalaması | 2 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Kapsama | 2 | 2 | 1 | 0 | 0 | 0 | 1 (%50.00) | 9.45–90.55 | +0.00 | 20 birim |
| Lojistik | 2 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| Bayes | 2 | 2 | 1 | 0 | 0 | 0 | 1 (%50.00) | 9.45–90.55 | +0.00 | 20 birim |
| Orman | 2 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–65.76 | -50.00 | 20 birim |
| XGBoost | 2 | 0 | 2 | 0 | 0 | 0 | 2 (%100.00) | 34.24–100.00 | +50.00 | 20 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 801 | 762 | 88 | 5 | 0 | 0 | 93 (%11.61) | 9.57–14.01 | +0.00 | 8010 birim |
| Tüm kurallar (vekil) | 801 | 771 | 69 | 2 | 0 | 0 | 71 (%8.86) | 7.09–11.03 | -2.75 | 8010 birim |
| Taklitçi (vekil) | 801 | 756 | 76 | 2 | 0 | 0 | 78 (%9.74) | 7.87–11.99 | -1.87 | 8010 birim |
| Döngü | 801 | 768 | 72 | 4 | 0 | 0 | 76 (%9.49) | 7.65–11.72 | -2.12 | 8010 birim |
| Frekans | 801 | 796 | 81 | 2 | 0 | 0 | 83 (%10.36) | 8.44–12.67 | -1.25 | 8010 birim |
| Astroloji | 801 | 741 | 79 | 6 | 0 | 0 | 85 (%10.61) | 8.66–12.94 | -1.00 | 8010 birim |
| Model ortalaması | 801 | 778 | 73 | 3 | 0 | 0 | 75 (%9.36) | 7.54–11.58 | -2.25 | 8010 birim |
| Kapsama | 801 | 775 | 79 | 3 | 0 | 0 | 82 (%10.24) | 8.32–12.53 | -1.37 | 8010 birim |
| Lojistik | 801 | 777 | 81 | 1 | 0 | 0 | 82 (%10.24) | 8.32–12.53 | -1.37 | 8010 birim |
| Bayes | 801 | 740 | 86 | 5 | 0 | 0 | 91 (%11.36) | 9.35–13.75 | -0.25 | 8010 birim |
| Orman | 801 | 767 | 88 | 4 | 0 | 0 | 92 (%11.49) | 9.46–13.88 | -0.12 | 8010 birim |
| XGBoost | 801 | 721 | 95 | 2 | 0 | 0 | 97 (%12.11) | 10.03–14.55 | +0.50 | 8010 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090039, Orman 0.090093, XGBoost 0.090206.
- #986 sonrası 15 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 102.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
