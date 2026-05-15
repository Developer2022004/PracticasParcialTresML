import json

#Todas las aplicaciones que son nativas de windows no es necesario colocar la ruta del archivo ejecutable, caso contrario si.
datos = {
    "abre": {
        "calculadora": "calc.exe",
        "bloc de notas": "notepad.exe",
        "paint": "mspaint.exe"
    }
}

#Archivo de json abierto en forma de escritura
with open("PracticaTres/comando.json","w",encoding="utf-8") as archivo:
    json.dump(datos,archivo,indent=4,ensure_ascii=False)
    
