#se instala la libreria pyjokes     CHISTES DE INTERNET
#se instala la libreria pywhatkit   BUSQUEDAS EN INTERNET
#se instala la libreria pyautogui

import speech_recognition as sr
import pyttsx3
import pyjokes
import pywhatkit
import pyautogui
import os
import wikipedia
import datetime
import cv2
import easygui as ventana
from tkinter import messagebox
import json
import subprocess
import random

escuchar = sr.Recognizer()
# hablar.say("Hi, My name is Maria")
# hablar.runAndWait()

def escucharIA():
    texto = ""
    while True:
        with sr.Microphone() as source:
            print("Escuchando.....")
            audio = escuchar.listen(source,phrase_time_limit=5)
            try:
                print("Reconociendo....")
                texto = escuchar.recognize_google(audio,language='es-US').lower()
                print(texto)
                break
            except Exception as ex:
                print('No te entendi') 
                hablarIA('I didnt understand, try again')
    return texto

def hablarIA(texto):
    hablar = pyttsx3.init()
    voces = hablar.getProperty('voices')
    velocidad = hablar.getProperty('rate')
    hablar.setProperty('rate',velocidad - 500)
    hablar.setProperty('voice',voces[1].id)
    hablar.say(texto)
    hablar.runAndWait()

def bienvenida():
    hablarIA("Hi, how can I help you?")

def contarChiste():
    print("hola")
    chiste = pyjokes.get_joke(language="en",category="neutral")
    hablarIA(chiste)
    
def buscarYouTube(comando):
    hablarIA("What do you want me to search for on YouTube?")
    nuevo_comando = escucharIA()
    buscar = comando.replace('buscar en youtube',nuevo_comando)
    # pywhatkit.search(buscar)
    pywhatkit.playonyt(buscar)

def buscarGoogle(comando):
    lista = ['google']
    op = comando.find('google')
    buscar = comando[op + len(lista[0]) + 1:]
    print(buscar)
    pywhatkit.search(buscar)
    
def buscarWiki(comando):
    wikipedia.set_lang('es')
    op = comando.find('wikipedia')
    buscar = comando[op + 10]
    #Nota: La propiedad setences funciona para traer una cantidad de oraciones de busqueda dentro de la pagina de wikipedia.
    resultado = wikipedia.summary(buscar,sentences=3)
    hablarIA(resultado)

def decirHora(comando):
    hablarIA(f'La hora es {datetime.datetime.now().strftime('%H:%M')}')

def decirFecha(comando):
    hablarIA(f'La fecha es {datetime.datetime.now().day} de {datetime.datetime.now().month} del {datetime.datetime.now().year} ')

def capturarPantalla(comando):
    hablarIA("capturando pantalla")
    captura = pyautogui.screenshot()
    nombre_archivo = ventana.filesavebox(msg="Selecciona la ubicacion a guardar",title="Guardar Captura",default="",filetypes=["*.jpg"])
    captura.save(nombre_archivo)
    
    ventana.msgbox(msg="Imagen Guardada",title="Info")
    imagen = cv2.imread(nombre_archivo)
    cv2.namedWindow("Captura",cv2.WINDOW_NORMAL)
    cv2.imshow("Captura",imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
def comandosJson(comando):
  
    with open("PracticaTres/comando.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    if "abre" in comando or "abrir" in comando:
        for index in datos['abre']:
            if index in comando: 
                programa = datos['abre'][index]
                subprocess.Popen(programa)
                break
            
def contarChiste(comando):
  
    with open("PracticaTres/chiste.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    if "cuéntame" in comando or "dime" in comando:
        chiste = random.choice(datos["chiste"])
        hablarIA(chiste)

bienvenida()

while True:
    comando = None
    comando = escucharIA()
        
    if 'youtube' in comando:
        buscarYouTube(comando)
        quit()
    
    if 'google' in comando:
        buscarGoogle(comando)
        quit()
    
    if 'wikipedia' in comando:
        buscarWiki(comando)
        quit()
        
    if 'la hora' in comando:
        decirHora(comando)
        quit()
    
    if 'la fecha' in comando:
        decirFecha(comando)
        quit()
    
    if 'captura pantalla' in comando:
        capturarPantalla(comando)
        quit()
    
    if 'abrir' in comando or "abre" in comando:
        comandosJson(comando)
        quit()
        break
    
    if 'cuéntame' in comando or "dime" in comando:
        contarChiste(comando)
        quit()
        break
    
    if 'salir' in comando:
        hablarIA("See you later!")
        break
