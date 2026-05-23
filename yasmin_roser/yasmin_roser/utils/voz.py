import speech_recognition as sr
from gtts import gTTS
import os
import rclpy


def hablar(texto):
    tts = gTTS(text=texto, lang='es')
    tts.save("/tmp/respuesta.mp3")
    os.system("mpg321 /tmp/respuesta.mp3")


def escuchar_comando():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        self.node.get_logger("Escuchando...")
        hablar("Estoy escuchando.")
        try:
            audio = recognizer.listen(source, timeout=5)
            comando = recognizer.recognize_google(audio, language="es-ES")
            self.node.get_logger(f"Comando reconocido: {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            self.node.get_logger("No entendí lo que dijiste.")
            hablar("No entendí lo que dijiste.")
        except sr.RequestError as e:
            self.node.get_logger(f"Error con el servicio de reconocimiento: {e}")
            hablar("Hubo un problema con el servicio de reconocimiento.")
    return ""


def preguntar_continuar():
    hablar("¿Deseas continuar al siguiente destino? Responde sí o no.")
    while True:
        respuesta = escuchar_comando()
        if "sí" in respuesta or "si" in respuesta:
            return True
        elif "no" in respuesta:
            return False
        else:
            hablar("Por favor, responde con sí o no.")