#RECONOCIMIENTO DE CARACTERES
#Instalar la siguiente libreria (tesseract) del siguiente link https://github.com/UB-Mannheim/tesseract/wiki
#instalar pytesseract
# from pathlib import Path
# Descargamos el paquete de idiomas para pytesseract https://github.com/tesseract-ocr/tessdata

import cv2
import pytesseract
import pyttsx3


#Creamos una ruta exacat si ocupaar diagonales con la letra (r)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

texto = cv2.imread("PracticaUno/textoescaneado.jpg")

#No se modifica la imagen original pero si una interpolacion para detecte el objeto
texto = cv2.resize(texto,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)

gris = cv2.cvtColor(texto,cv2.COLOR_BGR2GRAY)

#Aplicamos efecto Gaussiano para que resalte el texto
gaussian = cv2.GaussianBlur(gris,(5,5),0)

#Imagen binaria para encontrar pixeles
_, respuesta = cv2.threshold(gaussian,150,255,cv2.THRESH_BINARY + cv2.THRESH_OTSU)

#Esta tecnica solo funciona para imagenes donde no existe ruido y ademas es nitida
# salida = pytesseract.image_to_string(gris,lang='srp_latn')
salida = pytesseract.image_to_string(gris,lang='spa')
print(salida)


cv2.imshow("imagen",texto)
cv2.waitKey(0)
cv2.destroyAllWindows()