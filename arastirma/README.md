# Süper Loto · Sanal analiz

Son veri **#1002 · 2026-12-24**

## Çekilişten önce kaydedilen denemeler

[#1003 için sanal kayıt](sanal/1003.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 3 | 2 | 1 | 0 | 0 | 0 | 1 (%33.33) | 6.15–79.23 | +0.00 | 30 birim |
| Tüm kurallar | 3 | 3 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Taklitçi | 3 | 4 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Döngü | 3 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Frekans | 3 | 2 | 1 | 0 | 0 | 0 | 1 (%33.33) | 6.15–79.23 | +0.00 | 30 birim |
| Astroloji | 3 | 4 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Model ortalaması | 3 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Kapsama | 3 | 2 | 1 | 0 | 0 | 0 | 1 (%33.33) | 6.15–79.23 | +0.00 | 30 birim |
| Lojistik | 3 | 4 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| Bayes | 3 | 2 | 1 | 0 | 0 | 0 | 1 (%33.33) | 6.15–79.23 | +0.00 | 30 birim |
| Orman | 3 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–56.15 | -33.33 | 30 birim |
| XGBoost | 3 | 0 | 2 | 0 | 0 | 0 | 2 (%66.67) | 20.77–93.85 | +33.33 | 30 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 802 | 763 | 88 | 5 | 0 | 0 | 93 (%11.60) | 9.56–14.00 | +0.00 | 8020 birim |
| Tüm kurallar (vekil) | 802 | 772 | 69 | 2 | 0 | 0 | 71 (%8.85) | 7.08–11.02 | -2.74 | 8020 birim |
| Taklitçi (vekil) | 802 | 757 | 76 | 2 | 0 | 0 | 78 (%9.73) | 7.86–11.97 | -1.87 | 8020 birim |
| Döngü | 802 | 768 | 72 | 4 | 0 | 0 | 76 (%9.48) | 7.64–11.70 | -2.12 | 8020 birim |
| Frekans | 802 | 797 | 81 | 2 | 0 | 0 | 83 (%10.35) | 8.43–12.65 | -1.25 | 8020 birim |
| Astroloji | 802 | 742 | 79 | 6 | 0 | 0 | 85 (%10.60) | 8.65–12.92 | -1.00 | 8020 birim |
| Model ortalaması | 802 | 780 | 73 | 3 | 0 | 0 | 75 (%9.35) | 7.53–11.56 | -2.24 | 8020 birim |
| Kapsama | 802 | 775 | 79 | 3 | 0 | 0 | 82 (%10.22) | 8.31–12.51 | -1.37 | 8020 birim |
| Lojistik | 802 | 778 | 81 | 1 | 0 | 0 | 82 (%10.22) | 8.31–12.51 | -1.37 | 8020 birim |
| Bayes | 802 | 740 | 86 | 5 | 0 | 0 | 91 (%11.35) | 9.33–13.73 | -0.25 | 8020 birim |
| Orman | 802 | 767 | 88 | 4 | 0 | 0 | 92 (%11.47) | 9.45–13.86 | -0.12 | 8020 birim |
| XGBoost | 802 | 721 | 95 | 2 | 0 | 0 | 97 (%12.09) | 10.02–14.53 | +0.50 | 8020 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090039, Orman 0.090093, XGBoost 0.090206.
- #986 sonrası 16 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 102.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
