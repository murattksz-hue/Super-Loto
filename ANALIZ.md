# Sanal çekiliş araştırması

[Panoyu aç](arastirma/README.md)

Her çekilişte sekiz ana yöntem onar sanal kolon üretir. Dört modelin ayrı sonuçları da karşılaştırma için saklanır. Toplam 80 ana kolon ve 40 model kontrolü vardır. Para harcanmaz. Mevcut elle kupon üretimi ve kolon geçmişi değişmez.

## Çalıştırma

Linux ve Python 3.12 ile proje kökünde çalıştırın. Ek paketler yalnızca araştırma modülü için gereklidir.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-analiz.txt
.venv/bin/python arastirma.py
.venv/bin/python -m unittest discover -s tests -p test_arastirma.py
```

- `--kaydet` bir sonraki çekiliş için Türkiye saatiyle çekiliş günü 21.00 öncesinde bir kez sanal kayıt oluşturur. GitHub güncelleme işi sonuçları kaydettikten sonra bu seçeneği çalıştırır. Mevcut JSON kayıtları yenilenmez. Kaçırılan çekilişler için geriye dönük kayıt oluşturulmaz.
- `--tam` geçmişte iki hızlı vekilin yerine özgün `taklit_uret` aramasını her adımda çalıştırır. Saatler sürebilir. Arama çözüm bulamazsa işlem hata verir. Otomatik panoda hızlı sürüm kullanılır. İleri kayıtlar her zaman özgün aramayı kullanır.
- `--saat 21:30` Türkiye saatiyle varsayılan çekiliş anını belirler. CSV yalnızca tarih içerir. Gökyüzü hesabında bu varsayım kullanılır. JSON içindeki oluşturma zamanı ayrıdır.
- `--fiyat` ile sabit bir TL kolon fiyatı verilirse maliyet o fiyata göre hesaplanır. Tarihsel fiyatlar ve ikramiyeler bilinmediği için getiri hesabı yapılmaz.

## Yöntem

İlk 200 sonuç başlangıç verisidir. Her adımda hedef tarih ve sıra numarası biliniyor kabul edilir. Sonuç sayıları puanlamadan sonra geçmişe eklenir. Tarihsel kurallar arşiv üzerinde geliştirildiği için bağımsız doğrulama için ileri kayıtları izleyin. Tarihi ve numarası eşleşmeyen kayıtlar değerlendirilmez.

1. Rastgele yöntem 60 sayıyı çekiliş numarasıyla tohumlanmış bir karıştırmayla böler.
2. Tüm kuralların hızlı vekili 32 adaya kadar dener. İlk kolon geçmiş bir onluk dağılımını izler. Kalan sayılar döngü eksiklerine öncelik verilerek gruplanır. En düşük kemik cezası seçilir. Tüm zorunlu koşulları garanti etmez.
3. Taklitçi vekili ilk kolonun onluk dağılımını geçmişten örnekler. Diğer sayıları karıştırır. İki vekilin puanları özgün yöntemlere atfedilemez.
4. Döngü yöntemi ilk çekilişten başlayarak 60 sayı tamamlandıkça sıfırlanır. Eksikler bir arada gruplanır.
5. Frekans yöntemi 10, 25, 50, 100, 250 ve mevcut tüm geçmişteki oranları eşit ağırlıkla ortalar. Yetersiz geçmişte eldeki tüm veri kullanılır.
6. Astroloji yönteminde Ay evresi, Ay, Venüs ve Jüpiter burçları, Venüs–Jüpiter açısı (±6°), gün ve gezegen saati yöneticileri, tarih ve çekiliş numarası rakam kökleri kullanılır. Her eşleşen grupta sayı başına geçmiş isabetlere 1, örnek sayısına 10 eklenerek küçük grupların etkisi azaltılır. Oranlar toplanır. PyEphem ile yer merkezli ekliptik boylamlar, Ankara için gezegen saatleri hesaplanır. Astrolojik etkiler kanıtlanmamıştır.
7. Lojistik regresyon, Gauss Naif Bayes, rastgele orman ve XGBoost her sayının çıkma olasılığını altı frekans özelliğinden öğrenir. Eğitim örnekleri 26. çekilişle başlar. İlk eğitim 200 sonuç sonrasında, yeniden eğitim her 25 çekilişte gerçekleşir. Dört olasılığın aritmetik ortalaması ana modeldir. Frekans, astroloji ve modellerde sıralama altışarlı gruplara ayrılır.
8. Kapsama yöntemi 32 karıştırmadan kendi geçmişinde en az ikili tekrarı olanı seçer. Kapsama dosyası aynı yöntemin daha önce kullandığı ikili, üçlü ve tam kolon sayılarını gösterir.

## Sonuçları okuma

Her kupon 1–60 sayılarını birer kez kullanır. Bu yüzden her kuponda toplam altı eşleşme vardır. Ölçülen değer bunların tek bir kolonda ne sıklıkla toplandığıdır. Dört modelin Brier hatası sayı başına ortalama karesel olasılık hatasıdır. Karşılaştırma değeri her sayı için sabit %10 olasılıktır.

Monte Carlo deneyi bir milyon bağımsız altılıyı on ayrık kolonla karşılaştırır. Adil çekilişte her ayrık dağılım aynı olasılığa sahiptir. Filtre raporunda son sütun yalnız ilgili kural yüzünden elenen örnek sayısıdır. Çok sayıda yöntem denendiğinden tesadüfen öne çıkan sonuçlar beklenir. Ayrı güven aralıkları yöntem farkı için anlamlılık testi değildir.

Arşiv tablosu yalnız #986 sonrasındaki sonuçları, #986 itibarıyla seçilmiş sabit kolonlarla karşılaştırır. Kolonlar örtüşebildiğinden isabetler bağımsız değildir.

[Fark tablosu](arastirma/fark.csv) yalnız bir tarafın 3+ bildiği çekilişleri sayar. İki yönlü kesin McNemar testi aynı çekilişteki rastgele referansla karşılaştırma yapar. Bonferroni düzeltmesi 11 karşılaştırmayı hesaba katar. Bu düzeltme geçmişte denenip elenen diğer fikirleri kapsamaz.
