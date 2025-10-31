from keras.models import model_from_json
import numpy as np
from PIL import Image
import keyboard
import time
from mss import mss

# trex-runner.com web sitesi için koordinatlar
# Mouse ile yakalanan gerçek oyun koordinatları
mon = {"top":1006, "left":1192, "width":400, "height":150}
sct = mss()

width = 125
height = 50

# model yükle
import os
script_dir = os.path.dirname(os.path.abspath(__file__))
model = model_from_json(open(os.path.join(script_dir, "model_new.json"),"r").read())
model.load_weights(os.path.join(script_dir, "trex_weight_new.weights.h5"))

# down = 0, right = 1, up = 2
labels = ["Down", "Right", "Up"]

framerate_time = time.time()
counter = 0
i = 0
delay = 0.4
key_down_pressed = False

print("🌐 T-Rex Runner Web Sitesi Otomatik Oynatma Başlıyor...")
print("https://trex-runner.com/ sitesi Simple Browser'da açıldı!")
print("Web sayfasını tam ekran yapın veya oyun alanını büyütün!")
print("Oyun alanını ekranın ortasında konumlandırın!")
print("5 saniye sonra otomatik başlıyor...")
time.sleep(5)

# Web sitesinde oyunu başlatmak için Space tuşuna bas
print("🚀 Oyunu başlatıyorum...")
keyboard.press_and_release("space")
time.sleep(0.5)
# Emin olmak için bir kez daha
keyboard.press_and_release("space")
print("✅ Oyun başlatıldı! Yapay zeka web sitesinde oynuyor...")

while True:
    
    img = sct.grab(mon)
    im = Image.frombytes("RGB", img.size, img.rgb)
    im2 = np.array(im.convert("L").resize((width, height)))
    im2 = im2 / 255
    
    X =np.array([im2])
    X = X.reshape(X.shape[0], width, height, 1)
    r = model.predict(X)
    
    result = np.argmax(r)
    
    
    # Maksimum güven skoru ile kararı zorlayalım
    max_confidence = max(r[0])
    
    # Web sitesi için eşiği düşürelim ve daha agresif oynayalım
    if result == 0 and max_confidence > 0.6: # down = 0 (eğil)
        keyboard.press_and_release("down")
        print(f"🔽 Eğilme hareketi! Güven: {max_confidence:.2f}")
        time.sleep(0.1)
        
    elif result == 2 and max_confidence > 0.6:    # up = 2 (zıpla)
        # Web sitesi için Space tuşu
        keyboard.press_and_release("space")
        print(f"⬆️ Zıplama hareketi! Güven: {max_confidence:.2f}")
        time.sleep(0.15)  # Zıplama sonrası kısa bekleme
        
    elif result == 1 and max_confidence > 0.5: # right = 1 (normal koş)
        print(f"➡️ Normal koşu! Güven: {max_confidence:.2f}")
        
    # Eğer hiç hareket yoksa, düşük güvenle bile zıplamayı dene
    elif max_confidence < 0.5:
        print(f"❓ Belirsiz durum, güvenli zıplama! Güven: {max_confidence:.2f}")
        keyboard.press_and_release("space")
        time.sleep(0.1)
    
    counter += 1
    
    if (time.time() - framerate_time) > 1:
        
        counter = 0
        framerate_time = time.time()
        if i <= 1500:
            delay -= 0.003
        else:
            delay -= 0.005
        if delay < 0:
            delay = 0
            
        print("---------------------")
        print("Down: {} \nRight:{} \nUp: {} \n".format(r[0][0],r[0][1],r[0][2]))
        i += 1
        




























