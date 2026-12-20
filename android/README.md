# Süper Loto · Android

[İmzalı APK’yı indir](https://raw.githubusercontent.com/murattksz-hue/Super-Loto/main/android/dist/SuperLoto.apk) · Android 8.0 ve üzeri, güncel Android System WebView.

**Kupon üret** her dokunuşta bir sanal kolon ekler. Sayı seçimi sonraki kolonlarda sabit kalır. Altı sayının hepsi seçildiyse aynı çekilişte ikinci kez eklemek için seçimi değiştirin. Yıldız düğmesi kolonu favorilere ekler. Uygulama bilet satın almaz.

- **Sayılar** ekranında seçilen dönem az çıkan, çok çıkan ve geciken yöntemlerine de uygulanır. Bir sayının son görünümünü ve sık eşleştiği beş sayıyı inceleyebilirsiniz.
- **Gökyüzü** Ankara gezegen saatlerini, Ay evresini, burçları ve geçmiş sayı frekanslarını gösterir. Saatler Türkiye saatidir. Oyun 21.00'de kapanır. Gökyüzü 21.30 için hesaplanır. Astrolojinin kazanma olasılığını artırdığı gösterilmemiştir.
- **Pano** geçmiş ve ileri denemeleri, Monte Carlo sonuçlarını, kural ve döngü tablolarını içerir. Geniş tablolar yatay kaydırılabilir.
- **Arşiv** cihazda tutulan kolonları yeni sonuçlarla karşılaştırır. Uygulama verileri silinirse yerel arşiv silinir. GitHub'a kişisel kolonlar gönderilmez.

## Veri akışı

GitHub Actions sonuçları ve sanal analizleri oluşturur. Ardından `python3 android/veri.py` 32 çekilişlik takvimi ve tabloları `android/assets/data.json` dosyasında birleştirir. APK açılışta ve Güncelle düğmesine basıldığında bu dosyayı HTTPS üzerinden okur. İnternet yoksa son veri kullanılır. Yeni analiz beklenirken eski model verisi açıkça etiketlenir. Karma yöntem modeller arasından seçim yapar. Her modelin on hazır kolonu vardır. Yeniden birleştirmeler harman olarak gösterilir. Analizler telefonda yeniden eğitilmez.

Yeni APK sürümü yayımlandığında sürüm numarasını manifestte, veri üreticisinde ve arayüzde birlikte artırın. Pano indirme bağlantısını açar. Kurulum kullanıcı onayıyla yapılır.

## Derleme

Linux, JDK 21, Android SDK platform 35 ve build-tools 35.0.0 gerekir. ANDROID_HOME, KEYSTORE ve KS_PASS ortam değişkenlerini ayarlayıp `android/build.sh` çalıştırın. Yükseltmeler aynı özel imza anahtarını gerektirir. Anahtarı ve parolayı repoya eklemeyin.
