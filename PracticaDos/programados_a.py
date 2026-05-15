#instalamos un segundo reconocimiento de caracteres (easyocr)  Si no permite instalarlo a causa de permisos, cierra todos los procesos de Python
#instalamos una tercera forma de reconocimiento de caracteres paddleocr
#luego instalamos la libreria paddlepaddle
#por ultimo instalar la libreria paddlepaddle-gpu,  SOLO TARJETAS NVIDIA

import easyocr
lenguaje = easyocr.Reader(['es'])
resultado = lenguaje.readtext("PracticaUno/textoescaneado.jpg")

for(p1,texto,p2) in resultado:
    print(texto)