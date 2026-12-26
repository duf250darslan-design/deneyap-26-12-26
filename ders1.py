import cv2
import numpy as np
import matplotlib.pyplot as plt

# Görüntüyü oku
goruntu = cv2.imread("ornek_goruntu.jpg")

# Görüntünün okunup okunmadığını kontrol et
if goruntu is None:
    raise FileNotFoundError(
        "Görüntü bulunamadı. Dosya yolunu kontrol edin."
    )

# Temel bilgileri yazdır
print("Veri türü:", type(goruntu))
print("Dizi veri tipi:", goruntu.dtype)
print("Görüntü boyutları:", goruntu.shape)
print("Toplam eleman sayısı:", goruntu.size)
print("Toplam piksel sayısı:",
      goruntu.shape[0] * goruntu.shape[1])

# OpenCV'nin BGR görüntüsünü RGB'ye dönüştür
rgb_goruntu = cv2.cvtColor(
    goruntu, cv2.COLOR_BGR2RGB
)

# Görüntüyü göster
plt.imshow(rgb_goruntu)
plt.title("Orijinal Görüntü")
plt.axis("off")
plt.show()
