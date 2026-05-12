import speech_recognition as sr
from googletrans import Translator

mic = sr.Microphone()
recog = sr.Recognizer()

def transcribir_texto():
    with mic as audio:
        recog.adjust_for_ambient_noise(audio)
        audio_file = recog.listen(audio)
        
        try:
            transc = recog.reconize_google(audio_file, language="es-Es")
            
        except sr.UnknownValueError:
            transc = "Error, no se pudo reconocer el audio"
            
        except sr.UnknownValueError:
            transc = "Error, no se pudo reconocer el audio"
            
        except sr.UnknownValueError:
            transc = "Error, no se pudo conectar con la API"
            
    return(transc)