# Süper Loto · Sanal analiz

Son veri **#1003 · 2026-12-27**

## Çekilişten önce kaydedilen denemeler

[#1004 için sanal kayıt](sanal/1004.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 4 | 2 | 2 | 0 | 0 | 0 | 2 (%50.00) | 15.00–85.00 | +0.00 | 40 birim |
| Tüm kurallar | 4 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Taklitçi | 4 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Döngü | 4 | 4 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Frekans | 4 | 2 | 2 | 0 | 0 | 0 | 2 (%50.00) | 15.00–85.00 | +0.00 | 40 birim |
| Astroloji | 4 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Model ortalaması | 4 | 7 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Kapsama | 4 | 4 | 1 | 0 | 0 | 0 | 1 (%25.00) | 4.56–69.94 | -25.00 | 40 birim |
| Lojistik | 4 | 4 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| Bayes | 4 | 3 | 1 | 0 | 0 | 0 | 1 (%25.00) | 4.56–69.94 | -25.00 | 40 birim |
| Orman | 4 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–48.99 | -50.00 | 40 birim |
| XGBoost | 4 | 1 | 2 | 0 | 0 | 0 | 2 (%50.00) | 15.00–85.00 | +0.00 | 40 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 803 | 763 | 89 | 5 | 0 | 0 | 94 (%11.71) | 9.66–14.11 | +0.00 | 8030 birim |
| Tüm kurallar (vekil) | 803 | 774 | 69 | 2 | 0 | 0 | 71 (%8.84) | 7.07–11.01 | -2.86 | 8030 birim |
| Taklitçi (vekil) | 803 | 757 | 76 | 2 | 0 | 0 | 78 (%9.71) | 7.85–11.96 | -1.99 | 8030 birim |
| Döngü | 803 | 770 | 72 | 4 | 0 | 0 | 76 (%9.46) | 7.63–11.69 | -2.24 | 8030 birim |
| Frekans | 803 | 797 | 82 | 2 | 0 | 0 | 84 (%10.46) | 8.53–12.77 | -1.25 | 8030 birim |
| Astroloji | 803 | 743 | 79 | 6 | 0 | 0 | 85 (%10.59) | 8.64–12.90 | -1.12 | 8030 birim |
| Model ortalaması | 803 | 782 | 73 | 3 | 0 | 0 | 75 (%9.34) | 7.52–11.55 | -2.37 | 8030 birim |
| Kapsama | 803 | 777 | 79 | 3 | 0 | 0 | 82 (%10.21) | 8.30–12.50 | -1.49 | 8030 birim |
| Lojistik | 803 | 778 | 81 | 1 | 0 | 0 | 82 (%10.21) | 8.30–12.50 | -1.49 | 8030 birim |
| Bayes | 803 | 741 | 86 | 5 | 0 | 0 | 91 (%11.33) | 9.32–13.71 | -0.37 | 8030 birim |
| Orman | 803 | 770 | 88 | 4 | 0 | 0 | 92 (%11.46) | 9.44–13.85 | -0.25 | 8030 birim |
| XGBoost | 803 | 722 | 95 | 2 | 0 | 0 | 97 (%12.08) | 10.00–14.52 | +0.37 | 8030 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090038, Orman 0.090093, XGBoost 0.090205.
- #986 sonrası 17 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 127.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
