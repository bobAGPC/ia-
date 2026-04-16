import speech_recognition as sr

def ouvir():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Ouvindo...")
        audio = r.listen(source)

    try:
        comando = r.recognize_google(audio, language="pt-BR")
        print("Você:", comando)
        return comando.lower()
    except:
        return ""
