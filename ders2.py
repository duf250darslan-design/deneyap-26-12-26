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

# OpenCV'nin BGR görüntüsünü RGB'ye dönüştür
rgb_goruntu = cv2.cvtColor(
    goruntu, cv2.COLOR_BGR2RGB
)

# Görüntüdeki bir pikselin koordinatları
x = 10
y = 50

# Renkli görüntüde piksel değerini al
piksel = goruntu[y, x]

print("Pikselin BGR değeri:", piksel)
print("Mavi bileşen:", piksel[0])
print("Yeşil bileşen:", piksel[1])
print("Kırmızı bileşen:", piksel[2])

# Görüntüyü gri seviyeye dönüştür ve yan yana göster
gri = cv2.cvtColor(
    rgb_goruntu, cv2.COLOR_BGR2GRAY
)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(rgb_goruntu)
plt.title("Orijinal Renkli Görüntü")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(gri, cmap="gray", vmin=0, vmax=255)
plt.title("Gri Seviye Görüntü")
plt.axis("off")
plt.show()

# 4'lü komşuluk: üst, alt, sol, sağ
komsuluk_4 = np.array([
    gri[y-1, x],  # Üst
    gri[y+1, x],  # Alt
    gri[y, x-1],  # Sol
    gri[y, x+1]   # Sağ
])

# Diyagonal komşuluk: sol üst, sağ üst, sol alt, sağ alt
diyagonal = np.array([
    gri[y-1, x-1],  # Sol üst
    gri[y-1, x+1],  # Sağ üst
    gri[y+1, x-1],  # Sol alt
    gri[y+1, x+1]   # Sağ alt
])

print("\n4'lü komşuluk değerleri:")
print(komsuluk_4)

print("\nDiyagonal komşuluk değerleri:")
print(diyagonal)

# İki pikselin koordinatlarını belirle
x1, y1 = 10, 50
x2, y2 = 60, 80

# Öklid mesafesi
D_e = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Manhattan mesafesi
D_4 = abs(x2 - x1) + abs(y2 - y1)

# Satranç Tahtası mesafesi
D_8 = max(abs(x2 - x1), abs(y2 - y1))

# Sonuçları ekrana yazdır
print("Öklid mesafesi:", D_e)
print("Manhattan mesafesi:", D_4)
print("Satranç Tahtası mesafesi:", D_8)
