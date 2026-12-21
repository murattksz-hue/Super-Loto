# Süper Loto · Sanal analiz

Son veri **#1000 · 2026-12-20**

## Çekilişten önce kaydedilen denemeler

[#1001 için sanal kayıt](sanal/1001.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Tüm kurallar | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Taklitçi | 1 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Döngü | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Frekans | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Astroloji | 1 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Model ortalaması | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Kapsama | 1 | 0 | 1 | 0 | 0 | 0 | 1 (%100.00) | 20.65–100.00 | +100.00 | 10 birim |
| Lojistik | 1 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Bayes | 1 | 2 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| Orman | 1 | 1 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–79.35 | +0.00 | 10 birim |
| XGBoost | 1 | 0 | 1 | 0 | 0 | 0 | 1 (%100.00) | 20.65–100.00 | +100.00 | 10 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 800 | 762 | 87 | 5 | 0 | 0 | 92 (%11.50) | 9.47–13.90 | +0.00 | 8000 birim |
| Tüm kurallar (vekil) | 800 | 770 | 69 | 2 | 0 | 0 | 71 (%8.88) | 7.10–11.05 | -2.63 | 8000 birim |
| Taklitçi (vekil) | 800 | 756 | 76 | 2 | 0 | 0 | 78 (%9.75) | 7.88–12.00 | -1.75 | 8000 birim |
| Döngü | 800 | 767 | 72 | 4 | 0 | 0 | 76 (%9.50) | 7.66–11.73 | -2.00 | 8000 birim |
| Frekans | 800 | 796 | 80 | 2 | 0 | 0 | 82 (%10.25) | 8.33–12.55 | -1.25 | 8000 birim |
| Astroloji | 800 | 740 | 79 | 6 | 0 | 0 | 85 (%10.62) | 8.67–12.95 | -0.88 | 8000 birim |
| Model ortalaması | 800 | 776 | 73 | 3 | 0 | 0 | 75 (%9.38) | 7.54–11.59 | -2.13 | 8000 birim |
| Kapsama | 800 | 773 | 79 | 3 | 0 | 0 | 82 (%10.25) | 8.33–12.55 | -1.25 | 8000 birim |
| Lojistik | 800 | 776 | 81 | 1 | 0 | 0 | 82 (%10.25) | 8.33–12.55 | -1.25 | 8000 birim |
| Bayes | 800 | 740 | 85 | 5 | 0 | 0 | 90 (%11.25) | 9.24–13.63 | -0.25 | 8000 birim |
| Orman | 800 | 766 | 88 | 4 | 0 | 0 | 92 (%11.50) | 9.47–13.90 | +0.00 | 8000 birim |
| XGBoost | 800 | 721 | 94 | 2 | 0 | 0 | 96 (%12.00) | 9.93–14.44 | +0.50 | 8000 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090039, Orman 0.090093, XGBoost 0.090206.
- #986 sonrası 14 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 98.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
