
import cv2
import os

dataset_path = "veri_seti/train"
image_files = os.listdir(dataset_path)
image_path = os.path.join(dataset_path, image_files[0])
image = cv2.imread(image_path)

if image is not None:
    cv2.imshow("otopark goruntusu", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("goruntu okunamadi")
