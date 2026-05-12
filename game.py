from speech import *
import random
from googletrans import Translator

translator = Translator()

niveles = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}
lang = input("¿A qué idioma debo traducir? (ej: 'en', 'it', 'fr'): ")

def jugar(nivel):
    palabras = niveles[nivel]
    puntos = 0

    for i in range(3):
        palabra_azar = random.choice(palabras)
        print(f"Por favor, pronuncie esta palabra en ingles: {palabra_azar}")
        palabra_grabada = transcribir_texto()
        translated = translator.translate(palabra_azar, dest='en')
        translated = translated.text
        print(f"Dijiste: {palabra_grabada}")
        print("Palabra en ingles: ", translated)
        if palabra_grabada.lower() == translated:
            print("Correcto")
            puntos += 1
        else:
            print("palabra_grabada")
            print("Incorrecto")
    print(f"Obtuviste {puntos} puntos")
    
nivel = input("Elija un nivel: ")
while nivel != "facil" and nivel != "intermedio" and nivel != "dificil":
    nivel = input("Dificultad erronea")

jugar(nivel)