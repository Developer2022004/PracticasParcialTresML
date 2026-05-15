# -*- coding: utf-8 -*-
"""
Created on Fri May  8 11:10:54 2026

@author: JESUS EMMANUEL LR
"""
#NOTA SE REQUIERE CONTAR CON IMAGENES QUE NO CONTENGAN FONDO.
#Practica Tres
import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh

#Ubicarse en los ojos con refine_landmarks
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

img = cv2.imread("antifas.png",cv2.IMREAD_UNCHANGED)

camara = cv2.VideoCapture(0)

while True:
    r, frame = camara.read()
    if not r:
        break
    frame = cv2.flip(frame, 1)
    
    alto,ancho,_ = frame.shape
    
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    resultado = face_mesh.process(rgb)
    
    if resultado.multi_face_landmarks:
        for rostro in resultado.multi_face_landmarks:
            #ubicacion ojo izquierdo 33 y el derecho 263
            ojo_izquierdo = rostro.landmark[33]
            ojo_derecho = rostro.landmark[263]
            
            x1 = int(ojo_izquierdo.x * ancho)
            y1 = int(ojo_izquierdo.y * alto)
            x2 = int(ojo_derecho.x * ancho)
            y2 = int(ojo_derecho.y * alto)
            
            #Formula para cacular la distancia entre los ojos
            distancia = int(np.sqrt((x2-x1)**2 + (y2-y1)**2))

            ancho_lentes = int(distancia * 2)
            alto_lentes = int(ancho_lentes * img.shape[0] / img.shape[1])
            
            #Ajustar el ancho de los lentes al rostro de la persona
            lentes_ajustar = cv2.resize(img,(ancho_lentes,alto_lentes))
            
            #Coordenadas de cada ojo
            x= int((x1 + x2) / 2 - ancho_lentes / 2)
            y= int((y1 + y2) / 2 - alto_lentes / 2)
            
            #No se ubique fuera de las coordenadas del rostro
            if x < 0:
                x = 0
            if y < 0:
                y = 0
            
            if lentes_ajustar.shape[2] == 4: #si canal 2 es igual al canal 4 del rgb
                imgT = lentes_ajustar[:,:,:3]
                mascara = lentes_ajustar[:,:,3] / 255.0 #Se genera la transparencia de los lentes
                h, w, _ = imgT.shape
                
                if y + h < alto and x + w < ancho:
                    roi = frame[y:y+h, x:x+w]
                    
                    for c in range(3): #Por cada elemento que tenga los tres canales
                        roi[:,:,c] = (
                            imgT[:,:,c] * mascara + 
                            roi[:,:,c] * (1-mascara)
                            )
                        
                    frame[y:y+h,x:x+w] = roi
                    
    cv2.imshow("Filtro",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()