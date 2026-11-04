import os

dataset_path = "veri_seti/train"

image_extensions = (".jpg", ".jpeg", ".png")
image_files = []

for file in os.listdir(dataset_path):
    if file.lower().endswith(image_extensions):
        image_files.append(file)

print("Toplam görüntü sayısı:", len(image_files))