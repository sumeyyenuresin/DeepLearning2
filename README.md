# Evrişimsel Sinir Ağları ile Derin Öğrenme 🧠

TensorFlow/Keras ile **evrişimsel sinir ağları (CNN)** ve derin öğrenme tabanlı **nesne tespiti** üzerine projelerim.
Kendi topladığım verilerle eğittiğim modellerden R-CNN, YOLO ve SSD gibi nesne tespit yöntemlerine kadar uzanıyor.

*Convolutional neural networks and deep-learning-based object detection with TensorFlow/Keras and OpenCV.*

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
[![syntax check](https://github.com/sumeyyenuresin/DeepLearning2/actions/workflows/syntax.yml/badge.svg)](https://github.com/sumeyyenuresin/DeepLearning2/actions/workflows/syntax.yml)

## 🎮 Projeler — [`evrisimselSinirAglari`](evrisimselSinirAglari)

### 🦖 T-Rex oyununu oynayan yapay zekâ — [`trexProjesi`](evrisimselSinirAglari/trexProjesi)

[trex-runner.com](https://trex-runner.com) üzerindeki T-Rex (dinozor) oyununu oynayan bir CNN modeli.

| Dosya | Görevi |
|---|---|
| `mouse_koordinat.py` | Oyun alanının ekran koordinatlarını bulma |
| `trex_getData.py` | Oynarken ekran görüntüsü ve basılan tuşu kaydederek veri toplama |
| `trex_train.py` | Toplanan görüntülerle CNN modelini eğitme |
| `trex_play.py` | Eğitilen modelle oyunu otomatik oynama (`mss` ile ekran yakalama, `keyboard` ile tuş basma) |

### 🔢 Gerçek zamanlı rakam sınıflandırma — [`gercekZamanliRakamSiniflandirmaProjesi`](evrisimselSinirAglari/gercekZamanliRakamSiniflandirmaProjesi)

0–9 rakam görüntüleriyle eğitilen CNN modeli; kameraya gösterilen rakamı canlı olarak tahmin eder.

## 🔍 Nesne Tespiti — [`evrisimselSinirAglariNesneTespiti`](evrisimselSinirAglariNesneTespiti)

| Klasör | Konu |
|---|---|
| [1.rcnn](evrisimselSinirAglariNesneTespiti/1.rcnn) | R-CNN'i adım adım kurma: görüntü piramidi → kayan pencere → maksimum olmayan bastırma (NMS) → ResNet50 ile sınıflandırma → seçmeli arama → bölge önerisi ile nesne tespiti |
| [2.yolo](evrisimselSinirAglariNesneTespiti/2.yolo) | YOLOv3 ile COCO sınıflarında nesne tespiti |
| [3.ssd](evrisimselSinirAglariNesneTespiti/3.ssd) | MobileNet-SSD ile resimde ve gerçek zamanlı nesne tespiti |

## 🚀 Kurulum

```bash
git clone https://github.com/sumeyyenuresin/DeepLearning2.git
cd DeepLearning2
pip install -r requirements.txt
```

> **Not:** YOLOv3 bölümü `data/yolo.h5` model dosyasını bekler; bu dosya boyutu nedeniyle repoda yer almıyor.
> Darknet YOLOv3 ağırlıkları Keras `.h5` formatına dönüştürülerek bu klasöre konmalıdır.

## 🛠 Kullanılan teknolojiler

Python · TensorFlow / Keras · OpenCV · NumPy · scikit-learn · Matplotlib · seaborn · mss · keyboard · pyautogui
