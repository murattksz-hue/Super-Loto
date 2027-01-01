# Süper Loto · Sanal analiz

Son veri **#1005 · 2026-12-31**

## Çekilişten önce kaydedilen denemeler

[#1006 için sanal kayıt](sanal/1006.json)

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 6 | 2 | 4 | 0 | 0 | 0 | 4 (%66.67) | 30.00–90.32 | +0.00 | 60 birim |
| Tüm kurallar | 6 | 4 | 1 | 0 | 0 | 0 | 1 (%16.67) | 3.01–56.35 | -50.00 | 60 birim |
| Taklitçi | 6 | 6 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–39.03 | -66.67 | 60 birim |
| Döngü | 6 | 5 | 1 | 0 | 0 | 0 | 1 (%16.67) | 3.01–56.35 | -50.00 | 60 birim |
| Frekans | 6 | 5 | 2 | 0 | 0 | 0 | 2 (%33.33) | 9.68–70.00 | -33.33 | 60 birim |
| Astroloji | 6 | 6 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–39.03 | -66.67 | 60 birim |
| Model ortalaması | 6 | 10 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–39.03 | -66.67 | 60 birim |
| Kapsama | 6 | 4 | 3 | 0 | 0 | 0 | 3 (%50.00) | 18.76–81.24 | -16.67 | 60 birim |
| Lojistik | 6 | 5 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–39.03 | -66.67 | 60 birim |
| Bayes | 6 | 4 | 1 | 0 | 0 | 0 | 1 (%16.67) | 3.01–56.35 | -50.00 | 60 birim |
| Orman | 6 | 7 | 0 | 0 | 0 | 0 | 0 (%0.00) | 0.00–39.03 | -66.67 | 60 birim |
| XGBoost | 6 | 2 | 2 | 0 | 0 | 0 | 2 (%33.33) | 9.68–70.00 | -33.33 | 60 birim |

## Geçmiş simülasyonu

İlk 200 çekiliş başlangıç verisi. 2–6 sütunları kolon sayısını, 3+ en az bir kolonu üç veya daha fazla bilen çekilişleri gösterir.
Aralıklar her yöntem için ayrı Wilson güven aralığıdır. Farklar istatistiksel üstünlük kanıtı değildir.
Vekiller hızlı yaklaşımlardır. Son dört satır model ortalamasının ayrı bileşenleridir.

| Yöntem | Çekiliş | 2 | 3 | 4 | 5 | 6 | 3+ çekiliş | %95 aralık | Rastgeleye fark (puan) | Maliyet |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rastgele | 805 | 763 | 91 | 5 | 0 | 0 | 96 (%11.93) | 9.87–14.35 | +0.00 | 8050 birim |
| Tüm kurallar (vekil) | 805 | 775 | 69 | 2 | 0 | 0 | 71 (%8.82) | 7.05–10.98 | -3.11 | 8050 birim |
| Taklitçi (vekil) | 805 | 760 | 76 | 2 | 0 | 0 | 78 (%9.69) | 7.83–11.93 | -2.24 | 8050 birim |
| Döngü | 805 | 771 | 73 | 4 | 0 | 0 | 77 (%9.57) | 7.72–11.79 | -2.36 | 8050 birim |
| Frekans | 805 | 800 | 82 | 2 | 0 | 0 | 84 (%10.43) | 8.51–12.74 | -1.49 | 8050 birim |
| Astroloji | 805 | 744 | 79 | 6 | 0 | 0 | 85 (%10.56) | 8.62–12.87 | -1.37 | 8050 birim |
| Model ortalaması | 805 | 785 | 73 | 3 | 0 | 0 | 75 (%9.32) | 7.50–11.52 | -2.61 | 8050 birim |
| Kapsama | 805 | 777 | 81 | 3 | 0 | 0 | 84 (%10.43) | 8.51–12.74 | -1.49 | 8050 birim |
| Lojistik | 805 | 779 | 81 | 1 | 0 | 0 | 82 (%10.19) | 8.28–12.47 | -1.74 | 8050 birim |
| Bayes | 805 | 742 | 86 | 5 | 0 | 0 | 91 (%11.30) | 9.30–13.68 | -0.62 | 8050 birim |
| Orman | 805 | 772 | 88 | 4 | 0 | 0 | 92 (%11.43) | 9.41–13.81 | -0.50 | 8050 birim |
| XGBoost | 805 | 723 | 95 | 2 | 0 | 0 | 97 (%12.05) | 9.98–14.48 | +0.12 | 8050 birim |

## Kontroller

- Bir milyon rastgele çekilişte 3+ oranı %10.316.
- Brier hatası (düşük daha iyi, sabit %10 için 0.090000) Lojistik 0.090006, Bayes 0.090038, Orman 0.090093, XGBoost 0.090206.
- #986 sonrası 19 çekilişte 14292 eski kolonun 4+ eşleşme sayısı 143.
- Türkiye saatiyle oyun 21:00 itibarıyla kapanır. Analizde kullanılan çekiliş saati 21:30. Astroloji deneysel, tahmin üstünlüğü gösterilmedi.
- Her yöntem 10 sanal kolon kullanır. Birim, bir kolonun maliyetidir. Gerçek harcama yok.

[Yöntem ve sınırlamalar](../ANALIZ.md) · [İleri kayıtlar](ileri.csv) · [Geçmiş](gecmis.csv) · [Frekans](frekans.csv) · [Gökyüzü](gok.csv) · [Gruplar](astroloji.csv) · [Kapsama](kapsama.csv) · [Eski arşiv](arsiv.csv) · [Monte Carlo](monte.csv) · [Filtreler](filtre.csv) · [Eşleşmiş test](fark.csv)
