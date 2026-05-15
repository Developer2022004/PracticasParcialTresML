#se instala la libreria pyjokes     CHISTES DE INTERNET
#se instala la libreria pywhatkit   BUSQUEDAS EN INTERNET
#se instala la libreria pyautogui

import speech_recognition as sr
import pyttsx3
import pyjokes
import pywhatkit
import pyautogui
import os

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
    hablarIA("What do you want me to search for on Google?")
    nuevo_comando = escucharIA()
    buscar = comando.replace('buscar en google',nuevo_comando)
    pywhatkit.search(buscar)
    # pywhatkit.playonyt('musica mago de oz libro de las sombras')

bienvenida()

while True:
    comando = None
    comando = escucharIA()
    # hablarIA(comando)
    if 'chiste' in comando:
        contarChiste()
        
    if 'youtube' in comando:
        buscarYouTube(comando)
        quit()
    
    if 'google' in comando:
        buscarGoogle(comando)
        quit()
        
    if 'salir' in comando:
        hablarIA("See you later!")
        break
