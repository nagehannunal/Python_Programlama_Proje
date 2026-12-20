
import cv2
import json
import os
import tkinter as tk
from tkinter import filedialog
import numpy as np 

json_yolu = "veri_seti/train/_annotations.coco.json"

with open(json_yolu, "r", encoding="utf-8") as dosya:
    veri = json.load(dosya)

pencere = tk.Tk()
pencere.withdraw()

goruntu_yolu = filedialog.askopenfilename(
    title="Otopark Fotoğrafı Seç",
    initialdir="veri_seti/train",
    filetypes=[
        ("Resim Dosyaları", "*.jpg *.jpeg *.png")
    ]
)

if not goruntu_yolu:
    print("Herhangi bir fotoğraf seçilmedi.")
    exit()

goruntu_adi = os.path.basename(goruntu_yolu)

goruntu_bilgisi = None

for resim in veri["images"]:
    if resim["file_name"] == goruntu_adi:
        goruntu_bilgisi = resim
        break

if goruntu_bilgisi is None:
    print("Bu fotoğraf veri setinde bulunamadı!")
    print("Lütfen train klasöründeki bir fotoğrafı seçin.")
    exit()

"""goruntu = cv2.imread(goruntu_yolu)

if goruntu is None:
    print("Fotoğraf okunamadı!")
    exit()"""

try:
    dosya = np.fromfile(goruntu_yolu, dtype=np.uint8)
    goruntu = cv2.imdecode(dosya, cv2.IMREAD_COLOR)
except Exception as hata:
    print("Fotoğraf okuma hatası:", hata)
    goruntu = None

if goruntu is None:
    print("Fotoğraf okunamadı!")
    input("Çıkmak için Enter'a basın...")
    exit() 

goruntu_id = goruntu_bilgisi["id"]

siniflar = {}

for kategori in veri["categories"]:
    siniflar[kategori["id"]] = kategori["name"]


dolu_sayisi = 0
bos_sayisi = 0

for nesne in veri["annotations"]:

    if nesne["image_id"] == goruntu_id:

        sinif_adi = siniflar[nesne["category_id"]]

        x, y, w, h = nesne["bbox"]

        x, y, w, h = int(x), int(y), int(w), int(h)

        if sinif_adi == "space-empty":
            renk = (0, 255, 0)
            bos_sayisi += 1

        elif sinif_adi == "space-occupied":
            renk = (0, 0, 255)
            dolu_sayisi += 1

        else:
            continue

        cv2.rectangle(
            goruntu,
            (x, y),
            (x + w, y + h),
            renk,
            2
        )

