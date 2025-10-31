import cv2
import random
import numpy as np
import matplotlib.pyplot as plt
import os

def simple_selective_search(image, num_proposals=100):
    """
    OpenCV Selective Search alternatifi
    Farklı boyut ve konumlarda region proposals üretir
    """
    proposals = []
    h, w = image.shape[:2]
    
    # Farklı boyutlar ve aspect ratio'lar
    sizes = [50, 80, 120, 160, 200, 250]
    ratios = [0.5, 0.7, 1.0, 1.5, 2.0]
    
    for size in sizes:
        for ratio in ratios:
            # Width ve height hesapla
            if ratio >= 1.0:
                width = int(size * ratio)
                height = size
            else:
                width = size
                height = int(size / ratio)
            
            # Sınır kontrolü
            if width > w or height > h:
                continue
            
            # Grid based sampling
            step_x = max(20, width // 4)
            step_y = max(20, height // 4)
            
            for y in range(0, h - height, step_y):
                for x in range(0, w - width, step_x):
                    proposals.append((x, y, width, height))
                    if len(proposals) >= num_proposals:
                        break
                if len(proposals) >= num_proposals:
                    break
            if len(proposals) >= num_proposals:
                break
        if len(proposals) >= num_proposals:
            break
    
    return proposals[:num_proposals]

# Görüntü dosyalarını farklı konumlarda ara
possible_paths = [
    "pyramid.jpg",
    "../1.piramitGosterimi/pyramid.jpg",
    "../1.piramitGosterimi/husky.jpg",
    "husky.jpg"
]

image = None
used_path = None

print("=== SELECTIVE SEARCH DEMO ===")
print("Görüntü dosyası aranıyor...")

for path in possible_paths:
    if os.path.exists(path):
        try:
            img = cv2.imread(path)
            if img is not None:
                image = img
                used_path = path
                print(f"✓ Görüntü bulundu: {path}")
                break
        except Exception as e:
            print(f"✗ Yüklenme hatası {path}: {e}")

if image is None:
    print("⚠️  Hiçbir görüntü bulunamadı, test görüntüsü oluşturuluyor...")
    # Test görüntüsü oluştur
    image = np.zeros((600, 600, 3), dtype=np.uint8)
    # Renkli şekiller ekle
    cv2.rectangle(image, (50, 50), (200, 200), (255, 100, 100), -1)
    cv2.rectangle(image, (300, 100), (500, 300), (100, 255, 100), -1)
    cv2.circle(image, (400, 450), 80, (100, 100, 255), -1)
    cv2.ellipse(image, (150, 450), (100, 50), 0, 0, 360, (255, 255, 100), -1)
    used_path = "Oluşturulan test görüntüsü"

# Görüntüyü yeniden boyutlandır
image = cv2.resize(image, dsize=(600, 600))
print(f"Görüntü boyutu: {image.shape}")

# Selective Search alternatifi çalıştır
print("\n🔍 Region proposals oluşturuluyor...")
rects = simple_selective_search(image, num_proposals=50)
print(f"✓ {len(rects)} adet region proposal oluşturuldu")

# Görselleştirme için output oluştur
output = image.copy()

print("📦 Region proposals çiziliyor...")
for i, (x, y, w, h) in enumerate(rects):
    color = [random.randint(50, 255) for j in range(0, 3)]
    cv2.rectangle(output, (x, y), (x+w, y+h), color, 2)
    
    # İlk 10 proposal için numara ekle
    if i < 10:
        cv2.putText(output, str(i+1), (x+5, y+20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# Matplotlib ile görüntüleme (cv2.imshow yerine)
plt.figure(figsize=(16, 12))

# Orijinal görüntü
plt.subplot(2, 3, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title(f'Orijinal Görüntü\n{used_path}', fontsize=12)
plt.axis('off')

# Selective search sonucu
plt.subplot(2, 3, 2)
plt.imshow(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
plt.title(f'Selective Search Sonucu\n{len(rects)} Region Proposal', fontsize=12)
plt.axis('off')

# İlk 6 proposal'ı ayrı ayrı göster
plt.subplot(2, 3, 3)
if len(rects) >= 6:
    grid_size = 80
    grid = np.zeros((grid_size*2, grid_size*3, 3), dtype=np.uint8)
    
    for i in range(min(6, len(rects))):
        x, y, w, h = rects[i]
        roi = image[y:y+h, x:x+w]
        if roi.size > 0:
            roi_resized = cv2.resize(roi, (grid_size, grid_size))
            
            row = i // 3
            col = i % 3
            grid[row*grid_size:(row+1)*grid_size, 
                 col*grid_size:(col+1)*grid_size] = roi_resized
    
    plt.imshow(cv2.cvtColor(grid, cv2.COLOR_BGR2RGB))
    plt.title('İlk 6 Region Proposal', fontsize=12)
else:
    plt.text(0.5, 0.5, 'Yetersiz proposal', ha='center', va='center')
    plt.title('Region Proposals', fontsize=12)
plt.axis('off')

# Proposal boyut dağılımı
plt.subplot(2, 3, 4)
if rects:
    areas = [w * h for x, y, w, h in rects]
    plt.hist(areas, bins=15, alpha=0.7, color='skyblue', edgecolor='black')
    plt.xlabel('Alan (piksel²)')
    plt.ylabel('Frekans')
    plt.title('Proposal Alan Dağılımı')
    plt.grid(True, alpha=0.3)

# Aspect ratio dağılımı
plt.subplot(2, 3, 5)
if rects:
    ratios = [w / h for x, y, w, h in rects if h > 0]
    plt.hist(ratios, bins=15, alpha=0.7, color='lightcoral', edgecolor='black')
    plt.xlabel('En/Boy Oranı')
    plt.ylabel('Frekans')
    plt.title('Aspect Ratio Dağılımı')
    plt.grid(True, alpha=0.3)

# Bilgi paneli
plt.subplot(2, 3, 6)
plt.text(0.05, 0.95, '🎯 SELECTIVE SEARCH', fontsize=14, weight='bold', transform=plt.gca().transAxes)
plt.text(0.05, 0.85, f'Görüntü: {os.path.basename(used_path)}', fontsize=11, transform=plt.gca().transAxes)
plt.text(0.05, 0.8, f'Boyut: 600x600', fontsize=11, transform=plt.gca().transAxes)
plt.text(0.05, 0.75, f'Proposal sayısı: {len(rects)}', fontsize=11, transform=plt.gca().transAxes)

if rects:
    areas = [w * h for x, y, w, h in rects]
    plt.text(0.05, 0.65, f'Ortalama alan: {np.mean(areas):.0f}', fontsize=10, transform=plt.gca().transAxes)
    plt.text(0.05, 0.6, f'Min alan: {np.min(areas):.0f}', fontsize=10, transform=plt.gca().transAxes)
    plt.text(0.05, 0.55, f'Max alan: {np.max(areas):.0f}', fontsize=10, transform=plt.gca().transAxes)

plt.text(0.05, 0.45, '📝 AÇIKLAMA:', fontsize=12, weight='bold', transform=plt.gca().transAxes)
plt.text(0.05, 0.4, '• Region proposal algoritması', fontsize=10, transform=plt.gca().transAxes)
plt.text(0.05, 0.35, '• Nesne tespiti için ön işleme', fontsize=10, transform=plt.gca().transAxes)
plt.text(0.05, 0.3, '• R-CNN\'de kullanılır', fontsize=10, transform=plt.gca().transAxes)
plt.text(0.05, 0.25, '• Farklı boyut/oranlarında kutular', fontsize=10, transform=plt.gca().transAxes)

plt.text(0.05, 0.15, '⚠️  NOT:', fontsize=11, weight='bold', color='orange', transform=plt.gca().transAxes)
plt.text(0.05, 0.1, 'Bu basit bir simülasyondur.', fontsize=10, color='orange', transform=plt.gca().transAxes)
plt.text(0.05, 0.05, 'Gerçek SS için opencv-contrib gerekli.', fontsize=10, color='orange', transform=plt.gca().transAxes)

plt.axis('off')

plt.tight_layout()
plt.show()

print(f"\n✅ SELECTIVE SEARCH TAMAMLANDI")
print(f"📊 İstatistikler:")
print(f"   • Toplam proposal: {len(rects)}")
if rects:
    areas = [w * h for x, y, w, h in rects]
    print(f"   • Ortalama alan: {np.mean(areas):.0f} piksel²")
    print(f"   • Alan aralığı: {np.min(areas):.0f} - {np.max(areas):.0f}")

print(f"\n🔍 SELECTIVE SEARCH NEDİR?")
print(f"   • Nesne tespiti için region proposal üretir")
print(f"   • Hiyerarşik segmentasyon kullanır")
print(f"   • Renk, doku, boyut özelliklerini birleştirir")
print(f"   • R-CNN, Fast R-CNN'de temel bileşendir")