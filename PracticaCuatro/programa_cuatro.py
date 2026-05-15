#Instalar dependencia corresppondientes a las API KEY de las IAS
#pip install openai

import speech_recognition as sr
import pyttsx3
import pyjokes
import cv2
import json
import random
from openai import OpenAI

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
    return texto.lower()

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
    
def contarChiste(comando):
  
    with open("PracticaTres/chiste.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    if "cuéntame" in comando or "dime" in comando:
        chiste = random.choice(datos["chiste"])
        hablarIA(chiste)
       
client = OpenAI(
  api_key=""
)

clientDeepseek = OpenAI(
    api_key="",
    base_url=""
)
    
def buscarIA(comando):
    response = client.responses.create(
        model="gpt-5.4-mini",
        input=comando,
        store=True,
    )
    print(response.output_text)
    return response.output_text

def buscarDeepSeak(comando):
    respuesta = clientDeepseek.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role":"user",
                "content":comando
            }
        ]
    )
    return respuesta.choices[0].message.content
    
# bienvenida()
while True:
    comando = None
    comando = escucharIA()
    if "valeria" in comando:
        bienvenida()
        
        while True:
            comando = None
            comando = escucharIA()
            if "chiste" in comando:
                contarChiste(comando)
                break
            
            if "buscar" in comando or "busca" in comando:
                respuesta = buscarIA(comando)
                # respuesta = buscarDeepSeak(comando)
                hablarIA(respuesta)
        break