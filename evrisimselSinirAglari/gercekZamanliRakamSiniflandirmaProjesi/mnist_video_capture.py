import cv2
import pickle
import numpy as np
import tensorflow as tf

def preProcess(img):
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img = cv2.equalizeHist(img)
    img = img /255.0
    
    return img

cap = cv2.VideoCapture(0)
cap.set(3,480)
cap.set(4,480)

# Önce yeni model dosyasını deneyelim, yoksa eski modeli yükleyelim
try:
    model = tf.keras.models.load_model("model_trained_new.h5")
    print("✅ Yeni model yüklendi!")
except:
    try:
        pickle_in = open("model_trained_v4.p","rb")
        model = pickle.load(pickle_in)
        print("✅ Eski model yüklendi!")
    except:
        print("❌ HATA: Model dosyası bulunamadı!")
        exit()


while True:
    
    success, frame = cap.read()
    
    img = np.asarray(frame)
    img = cv2.resize(img, (32,32))
    img = preProcess(img)
    
    img = img.reshape(1,32,32,1)
    
    # predict
    predictions = model.predict(img)
    classIndex = int(np.argmax(predictions))
    probVal = np.amax(predictions)
    print(classIndex, probVal)
    
    if probVal > 0.7:
        cv2.putText(frame, str(classIndex)+ "   "+ str(probVal), (50,50),cv2.FONT_HERSHEY_DUPLEX, 1,(0,255,0),1)

    cv2.imshow("Rakam Siniflandirma",frame)

    if cv2.waitKey(1) & 0xFF == ord("q"): break    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    