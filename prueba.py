from googletrans import Translator

text = "Hello"
translator = Translator()
translated = translator.translate(text, dest='it')
print("Traduccion al ingles:", translated.text)