#RECONOCIMIENTO DE CARACTERES
#Instalar la siguiente libreria (tesseract) del siguiente link https://github.com/UB-Mannheim/tesseract/wiki
#instalar pytesseract
# from pathlib import Path

import cv2
import pytesseract
import pyttsx3

def reproducirVoz(mensaje):
    voz = pyttsx3.init()
    voces = voz.getProperty('voices')
    voz.setProperty('rate',150)
    voz.setProperty('volume',1)
    voz.setProperty('voice',voces[1].id)
    voz.say(mensaje)
    voz.runAndWait()
    

#Creamos una ruta exacat si ocupaar diagonales con la letra (r)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

texto = cv2.imread("PracticaUno/texto.png")
gris = cv2.cvtColor(texto,cv2.COLOR_BGR2GRAY)

#Esta tecnica solo funciona para imagenes donde no existe ruido y ademas es nitida
salida = pytesseract.image_to_string(gris)

print(salida)

reproducirVoz(salida)

cv2.imshow("imagen",texto)
cv2.waitKey(0)
cv2.destroyAllWindows()