
import cv2

image = cv2.imread("veri_seti/train/" + "2012-09-11_15_16_58_jpg.rf.61d961a86c9a16694403dfcb72cd450c.jpg")
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur_image = cv2.GaussianBlur(gray_image, (5, 5), 0)

cv2.imshow("orijinal goruntu", image)
cv2.imshow("gri tonlamali goruntu", gray_image)
cv2.imshow("bulanik goruntu", blur_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

