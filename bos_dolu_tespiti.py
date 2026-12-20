
import json
import os

# Veri seti dosyası
json_yolu = "veri_seti/train/_annotations.coco.json"

# JSON dosyasını oku
with open(json_yolu, "r", encoding="utf-8") as dosya:
    veri = json.load(dosya)

# Sınıf numaralarını isimlerle eşleştir
siniflar = {}

for kategori in veri["categories"]:
    siniflar[kategori["id"]] = kategori["name"]

# İncelenecek görüntüyü seç
goruntu_id = veri["images"][0]["id"]

# Sayaçları oluştur
dolu_sayisi = 0
bos_sayisi = 0

# Görüntüye ait nesneleri incele
for nesne in veri["annotations"]:

    if nesne["image_id"] == goruntu_id:

        sinif_id = nesne["category_id"]
        sinif_adi = siniflar[sinif_id]

        if sinif_adi == "space-empty":
            bos_sayisi += 1

        elif sinif_adi == "space-occupied":
            dolu_sayisi += 1

# Toplam park alanı
toplam_alan = dolu_sayisi + bos_sayisi

# Doluluk oranı
if toplam_alan > 0:
    doluluk_orani = (dolu_sayisi / toplam_alan) * 100
    bosluk_orani = (bos_sayisi / toplam_alan) * 100
else:
    doluluk_orani = 0
    bosluk_orani = 0

# Sonuçları ekrana yazdır
print("OTOPARK DOLULUK ANALİZİ")
print("--------------------------")

print("Toplam park alanı:", toplam_alan)
print("Dolu park alanı:", dolu_sayisi)
print("Boş park alanı:", bos_sayisi)

print("--------------------------")
print("Doluluk oranı: %", round(doluluk_orani, 2))
print("Boşluk oranı: %", round(bosluk_orani, 2))
