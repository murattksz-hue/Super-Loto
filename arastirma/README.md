# Süper Loto · Sanal analiz

Son veri **#1004 · 2026-12-29**

## Çekilişten önce kaydedilen denemeler

[#1005 için sanal kayıt](sanal/1005.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 5 | 2 | 3 | 0 | 0 | 0 | 3 (%60.00) | 23.07–88.24 | +0.00 | 50 birim |
| Tüm kurallar | 5 | 3 | 1 | 0 | 0 | 0 | 1 (%20.00) | 3.62–62.45 | -40.00 | 50 birim |
| Taklitçi | 5 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–43.45 | -60.00 | 50 birim |
| Döngü | 5 | 4 | 1 | 0 | 0 | 0 | 1 (%20.00) | 3.62–62.45 | -40.00 | 50 birim |
| Frekans | 5 | 3 | 2 | 0 | 0 | 0 | 2 (%40.00) | 11.76–76.93 | -20.00 | 50 birim |
| Astroloji | 5 | 6 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–43.45 | -60.00 | 50 birim |
| Model ortalaması | 5 | 9 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–43.45 | -60.00 | 50 birim |
| Kapsama | 5 | 4 | 2 | 0 | 0 | 0 | 2 (%40.00) | 11.76–76.93 | -20.00 | 50 birim |
| Lojistik | 5 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–43.45 | -60.00 | 50 birim |
| Bayes | 5 | 4 | 1 | 0 | 0 | 0 | 1 (%20.00) | 3.62–62.45 | -40.00 | 50 birim |
| Orman | 5 | 6 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–43.45 | -60.00 | 50 birim |
| XGBoost | 5 | 1 | 2 | 0 | 0 | 0 | 2 (%40.00) | 11.76–76.93 | -20.00 | 50 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 804 | 763 | 90 | 5 | 0 | 0 | 95 (%11.82) | 9.76–14.23 | +0.00 | 8040 birim |
| Tüm kurallar (vekil) | 804 | 775 | 69 | 2 | 0 | 0 | 71 (%8.83) | 7.06–10.99 | -2.99 | 8040 birim |
| Taklitçi (vekil) | 804 | 758 | 76 | 2 | 0 | 0 | 78 (%9.70) | 7.84–11.94 | -2.11 | 8040 birim |
| Döngü | 804 | 770 | 73 | 4 | 0 | 0 | 77 (%9.58) | 7.73–11.81 | -2.24 | 8040 birim |
| Frekans | 804 | 798 | 82 | 2 | 0 | 0 | 84 (%10.45) | 8.52–12.75 | -1.37 | 8040 birim |
| Astroloji | 804 | 744 | 79 | 6 | 0 | 0 | 85 (%10.57) | 8.63–12.89 | -1.24 | 8040 birim |
| Model ortalaması | 804 | 784 | 73 | 3 | 0 | 0 | 75 (%9.33) | 7.51–11.54 | -2.49 | 8040 birim |
| Kapsama | 804 | 777 | 80 | 3 | 0 | 0 | 83 (%10.32) | 8.41–12.62 | -1.49 | 8040 birim |
| Lojistik | 804 | 779 | 81 | 1 | 0 | 0 | 82 (%10.20) | 8.29–12.48 | -1.62 | 8040 birim |
| Bayes | 804 | 742 | 86 | 5 | 0 | 0 | 91 (%11.32) | 9.31–13.69 | -0.50 | 8040 birim |
| Orman | 804 | 771 | 88 | 4 | 0 | 0 | 92 (%11.44) | 9.42–13.83 | -0.37 | 8040 birim |
| XGBoost | 804 | 722 | 95 | 2 | 0 | 0 | 97 (%12.06) | 9.99–14.50 | +0.25 | 8040 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090038, Orman 0.090093, XGBoost 0.090205.
- #986 sonrası 18 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 140.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
