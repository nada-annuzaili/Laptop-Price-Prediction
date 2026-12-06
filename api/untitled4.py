# -*- coding: utf-8 -*-
"""
Created on Sun Jan 18 11:09:52 2026

@author: ALMASDAR
"""

import cv2

image = cv2.imread("face.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

face_cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
smile_cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")

faces = face_cas.detectMultiScale(gray, 1.3, 5)

for (x,y,w,h) in faces:
    cv2.rectangle(image,(x,y),(x+w,y+h),(255,0,0),2)
    roi_gray = gray[y:y+h, x:x+w]
    roi_color = image[y:y+h, x:x+w]

    eyes = eye_cas.detectMultiScale(roi_gray)
    for (ex,ey,ew,eh) in eyes:
        cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(0,255,0),2)

    smiles = smile_cas.detectMultiScale(roi_gray, 1.7, 22)
    for (sx,sy,sw,sh) in smiles:
        cv2.rectangle(roi_color,(sx,sy),(sx+sw,sy+sh),(0,0,255),2)

cv2.imshow("Result", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
