import json

#Todas las aplicaciones que son nativas de windows no es necesario colocar la ruta del archivo ejecutable, caso contrario si.
datos = {
    "chiste": [
        "Doctor, ¿voy a perder la memoria?, No lo sé… eso lo veremos con el tiempo. ¿Con qué tiempo?",
        "Mi psicólogo me dijo que dejara de hablarle a gente que no existe, pero no quiero dejar solos a mis amigos.",
        "¿Qué tal te fue en el examen de vida?, Reprobé pero al menos ya no tengo que repetirlo.",
        "Me dijeron que siguiera mis sueños, así que me volví a dormir.",
        "¿Cuál es el colmo de un pesimista. Comprar velas aromáticas por si todo se apaga.",
        "¿Qué hace una abeja en el gimnasio? ¡Zum-ba!",
        "¿Cómo se despiden los químicos? Ácido un placer.",
        "¿Qué le dice un techo a otro? Techo de menos.",
        "¿Por qué el libro de matemáticas estaba triste? Porque tenía muchos problemas.",
        "¿Qué hace una computadora cuando tiene frío? Se pone un byte."
    ]
}

#Archivo de json abierto en forma de escritura
with open("PracticaTres/chiste.json","w",encoding="utf-8") as archivo:
    json.dump(datos,archivo,indent=4,ensure_ascii=False)
    
