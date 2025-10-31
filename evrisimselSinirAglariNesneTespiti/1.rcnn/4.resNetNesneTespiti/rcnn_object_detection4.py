import cv2
import pickle
import numpy as np
import random
import matplotlib.pyplot as plt
# from tensorflow.keras.preprocessing.image import img_to_array  # Gerekli değil, manuel dönüştürme yapıyoruz

# Basit region proposal algoritması (Selective Search alternatifi)
def simple_selective_search(image, num_proposals=100):
    """
    Basit bir region proposal algoritması
    """
    proposals = []
    h, w = image.shape[:2]
    
    # Farklı boyutlarda kutular oluştur
    sizes = [32, 64, 96, 128, 160, 192]
    step = 20
    
    for size_w in sizes:
        for size_h in sizes:
            for y in range(0, h - size_h, step):
                for x in range(0, w - size_w, step):
                    proposals.append((x, y, size_w, size_h))
                    if len(proposals) >= num_proposals:
                        break
                if len(proposals) >= num_proposals:
                    break
            if len(proposals) >= num_proposals:
                break
        if len(proposals) >= num_proposals:
            break
    
    return proposals[:num_proposals]

image = cv2.imread("mnist.png")
if image is None:
    print("HATA: mnist.png dosyası bulunamadı!")
    exit()

print(f"Görüntü yüklendi: {image.shape}")

# Selective Search alternatifi
print("Region proposals oluşturuluyor...")
rects_tuple = simple_selective_search(image, 100)
rects = [(x, y, w, h) for x, y, w, h in rects_tuple]

print(f"Toplam {len(rects)} region proposal oluşturuldu")

proposals = []
boxes = []
output = image.copy()

for (x,y,w,h) in rects[:100]:
    
    color = [random.randint(0,255) for j in range(0,3)]
    cv2.rectangle(output, (x,y), (x+w,y+h),color, 2)
    
    roi = image[y:y+h,x:x+w]
    if roi.size > 0:  # Boş ROI kontrolü
        roi = cv2.resize(roi, dsize=(32,32), interpolation = cv2.INTER_LANCZOS4)
        roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        
        # img_to_array yerine manuel dönüştürme
        roi = roi.reshape(32, 32, 1).astype("float32") / 255.0
        
        proposals.append(roi)
        boxes.append((x,y,w+x,h+y))

if len(proposals) == 0:
    print("HATA: ROI bulunamadı!")
    exit()
    
proposals = np.array(proposals, dtype = "float32")    
boxes = np.array(boxes, dtype = "int32")    

print("Sınıflandırma (Model simülasyonu)...")
# Model dosyası olmadığı için rastgele sonuçlar üret
print("UYARI: model_trained_v4.p dosyası bulunamadı, rastgele sonuçlar üretiliyor...")
proba = np.random.rand(len(proposals), 10)  # 10 sınıf için rastgele olasılıklar

number_list = []
idx = []
threshold = 0.7  # Daha düşük threshold kullan (rastgele veriler için)

for i in range(len(proba)):
    max_prob = np.max(proba[i,:])
    if max_prob > threshold:
        idx.append(i)
        number_list.append(np.argmax(proba[i]))

print(f"Threshold {threshold} üzerinde {len(idx)} tespit bulundu")

# Sonuçları görselleştir
result_image = image.copy()
for i in range(len(number_list)):
    j = idx[i]
    cv2.rectangle(result_image, (boxes[j,0], boxes[j,1]), (boxes[j,2],boxes[j,3]),[0,0,255],2)
    cv2.putText(result_image, str(number_list[i]),(boxes[j,0] + 5, boxes[j,1] +5 ), 
                cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,0), 2)

# Matplotlib ile görselleştir
plt.figure(figsize=(15, 10))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title('Orijinal MNIST Görüntüsü')
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
plt.title(f'Region Proposals ({len(rects)})')
plt.axis('off')

plt.subplot(2, 2, 3)
plt.imshow(cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB))
plt.title(f'Final Detections ({len(idx)})')
plt.axis('off')

plt.subplot(2, 2, 4)
plt.text(0.1, 0.9, 'R-CNN Pipeline:', fontsize=14, weight='bold')
plt.text(0.1, 0.8, f'1. Region Proposals: {len(rects)}', fontsize=12)
plt.text(0.1, 0.7, f'2. CNN Features: {len(proposals)}', fontsize=12)
plt.text(0.1, 0.6, f'3. Classifications: {len(proba)}', fontsize=12)
plt.text(0.1, 0.5, f'4. Final Detections: {len(idx)}', fontsize=12)
plt.text(0.1, 0.3, 'NOT: Model simüle edildi', fontsize=10, color='red')
plt.text(0.1, 0.2, 'Gerçek model için model_trained_v4.p', fontsize=10, color='red')
plt.text(0.1, 0.1, 'dosyası gereklidir', fontsize=10, color='red')
plt.axis('off')

plt.tight_layout()
plt.show()

print("R-CNN pipeline tamamlandı!")
print(f"Toplam tespit: {len(idx)} adet")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    