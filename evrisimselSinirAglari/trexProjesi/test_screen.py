from mss import mss
from PIL import Image
import time

# Mevcut koordinatlar
mon = {"top":250, "left":350, "width":400, "height":200}
sct = mss()

print("📸 Ekran görüntüsü alıyorum...")
print(f"Koordinatlar: {mon}")

# Ekran görüntüsü al
img = sct.grab(mon)
im = Image.frombytes("RGB", img.size, img.rgb)

# Kaydet
filename = "screen_capture_test.png"
im.save(filename)
print(f"✅ Görüntü kaydedildi: {filename}")
print("🔍 Bu dosyayı açıp script'in ne gördüğünü kontrol edin!")

# Boyut bilgisi
print(f"📏 Görüntü boyutu: {im.size}")