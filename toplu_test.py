
import json
import os

json_yolu = "veri_seti/train/_annotations.coco.json"

with open(json_yolu, "r", encoding="utf-8") as dosya:
    veri = json.load(dosya)

siniflar = {}

for kategori in veri["categories"]:
    siniflar[kategori["id"]] = kategori["name"]

etiketler = {}

for nesne in veri["annotations"]:

    goruntu_id = nesne["image_id"]
    sinif_adi = siniflar[nesne["category_id"]]

    if goruntu_id not in etiketler:
        etiketler[goruntu_id] = {
            "dolu": 0,
            "bos": 0
        }

    if sinif_adi == "space-empty":
        etiketler[goruntu_id]["bos"] += 1

    elif sinif_adi == "space-occupied":
        etiketler[goruntu_id]["dolu"] += 1

toplam_dolu = 0
toplam_bos = 0

print("TOPLU OTOPARK TESTİ")
print("=" * 55)

for goruntu in veri["images"][:20]:

    goruntu_id = goruntu["id"]
    goruntu_adi = goruntu["file_name"]

    sayilar = etiketler.get(
        goruntu_id,
        {"dolu": 0, "bos": 0}
    )

    dolu = sayilar["dolu"]
    bos = sayilar["bos"]

    toplam = dolu + bos

    if toplam > 0:
        oran = (dolu / toplam) * 100
    else:
        oran = 0

    toplam_dolu += dolu
    toplam_bos += bos

    print("\nGörüntü:", goruntu_adi)
    print("Dolu alan:", dolu)
    print("Boş alan:", bos)
    print("Toplam alan:", toplam)
    print("Doluluk oranı: %", round(oran, 2))


genel_toplam = toplam_dolu + toplam_bos

if genel_toplam > 0:
    genel_oran = (toplam_dolu / genel_toplam) * 100
else:
    genel_oran = 0

print("\n" + "=" * 55)
print("GENEL TEST SONUÇLARI")
print("=" * 55)

print("Test edilen görüntü:", 20)
print("Toplam dolu alan:", toplam_dolu)
print("Toplam boş alan:", toplam_bos)
print("Genel doluluk oranı: %", round(genel_oran, 2))
