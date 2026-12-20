# Python_Programlama_Projesi - Görüntü İşleme Tabanlı Otopark Doluluk Oranı ve Takip Sistemi
Bu projede, bir otoparktaki park yerlerinin durumunu bilgisayarlı görü ve görüntü işleme yöntemleriyle anlık olarak tespit eden bir sistem geliştirilecektir. Sistem, kamera veya video görüntülerini analiz ederek boş park yerlerini yeşil renkli görselleştirmelerle gösterecek, anlık doluluk oranını hesaplayacak ve çalışma seansı sonunda gün içindeki en yoğun saatleri raporlayacaktır. Böylece sürücülerin boş yerleri kolayca bulmasını ve otopark kapasitesinin verimli takip edilmesini sağlayan pratik bir otomasyon çözümü sunulması amaçlanmaktadır.

Projede kullanılan veri seti: https://www.kaggle.com/datasets/ammarnassanalhajali/pklot-dataset?resource=download

## Projenin Özellikleri

- Kullanıcının bilgisayarından otopark fotoğrafı seçebilmesi
- Boş park alanlarının yeşil renkle gösterilmesi
- Dolu park alanlarının kırmızı renkle gösterilmesi
- Toplam, boş ve dolu park alanlarının hesaplanması
- Otopark doluluk oranının yüzde olarak gösterilmesi
- Analiz sonuçlarının terminale yazdırılması
- Analiz edilen görüntünün kaydedilmesi
- Birden fazla görüntü üzerinde toplu doluluk analizi yapılması

## Proje Dosyaları

- **main.py:** Ana uygulama ve otopark doluluk analizi.
- **bos_dolu_tespiti.py:** Boş ve dolu park alanlarının sayılması.
- **goruntu_ayarlari.py:** Gri tonlama ve bulanıklaştırma işlemlerinin denenmesi.
- **toplu_test.py:** Birden fazla görüntünün doluluk oranlarının hesaplanması.
- **ver_seti_kontrolu.py:** Veri setindeki dosya ve klasörlerin incelenmesi.

