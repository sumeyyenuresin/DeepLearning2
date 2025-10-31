import pyautogui
import time
import mss
import mss.tools

print("🖱️  Mouse Koordinat Yakalayıcı")
print("=" * 50)
print("👉 Mouse'unuzu T-Rex dinozorunun üzerine getirin")
print("⏰ 5 saniye sonra koordinat yakalanacak...")
print()

for i in range(5, 0, -1):
    print(f"⏳ {i}...")
    time.sleep(1)

# Mouse pozisyonunu yakala
mouse_x, mouse_y = pyautogui.position()
print(f"🎯 Mouse pozisyonu: x={mouse_x}, y={mouse_y}")

# Oyun alanı için tahmin edilen koordinatlar
# Dinozor pozisyonundan oyun alanını tahmin et
game_x = mouse_x - 100  # Dinozorun solundan başla
game_y = mouse_y - 50   # Dinozorun biraz üstünden başla
game_width = 400        # Oyun genişliği
game_height = 150       # Oyun yüksekliği

# Negatif koordinatları düzelt
if game_x < 0:
    game_x = 0
if game_y < 0:
    game_y = 0

print(f"🎮 Tahmin edilen oyun alanı:")
print(f"   x={game_x}, y={game_y}")
print(f"   genişlik={game_width}, yükseklik={game_height}")

# Test screenshot'ı çek
with mss.mss() as sct:
    monitor = {'top': game_y, 'left': game_x, 'width': game_width, 'height': game_height}
    img = sct.grab(monitor)
    
    filename = 'mouse_konum_test.png'
    mss.tools.to_png(img.rgb, img.size, output=filename)
    
    print(f"📸 Test görüntüsü kaydedildi: {filename}")
    print("🔍 Bu dosyayı açıp dinozorun görünüp görünmediğini kontrol edin!")

print()
print("📝 Eğer dinozor görünüyorsa, bu koordinatları kullanacağız:")
print(f"x, y, width, height = {game_x}, {game_y}, {game_width}, {game_height}")