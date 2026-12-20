import os
import json

# Veri seti klasörümüz
dataset_path = "veri_seti"

# Klasörleri listeleyelim
print("VERİ SETİ KLASÖRLERİ")

for klasor in os.listdir(dataset_path):
    klasor_yolu = os.path.join(dataset_path, klasor)

    if os.path.isdir(klasor_yolu):
        print("\nKlasör:", klasor)

        dosyalar = os.listdir(klasor_yolu)

        print("Dosya sayısı:", len(dosyalar))

        for dosya in dosyalar[:5]:
            print(" -", dosya)

# JSON dosyalarını inceleyelim
print("\nJSON DOSYALARI")

for kok, klasorler, dosyalar in os.walk(dataset_path):
    for dosya in dosyalar:
        if dosya.endswith(".json"):
            print(os.path.join(kok, dosya))
