import string
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

SAMPLE_RATE = 44100
recognizer = sr.Recognizer()
translator = Translator()


def limpiar_texto(texto):
    """Convierte el texto a minúsculas y elimina espacios extra y puntuación."""
    texto = texto.lower().strip()
    return texto.translate(str.maketrans("", "", string.punctuation))


def grabar_audio(duracion=4, archivo="output.wav"):
    """Graba audio desde el micrófono y lo guarda en un archivo .wav."""
    recording = sd.rec(
        int(duracion * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    wav.write(archivo, SAMPLE_RATE, recording)


def reconocer_voz(archivo="output.wav", idioma="en-US"):
    """
    Transcribe el archivo .wav a texto en minúsculas.
    Devuelve una tupla: (texto_reconocido, mensaje_error)
    """
    with sr.AudioFile(archivo) as source:
        audio = recognizer.record(source)

    try:
        recognized = recognizer.recognize_google(audio, language=idioma)
        return limpiar_texto(recognized), None
    except sr.UnknownValueError:
        return None, "❌ No se pudo entender lo que dijiste. Habla más claro."
    except sr.RequestError as e:
        return None, f"⚠️ Error del servicio de voz: {e}"


def traducir_a_ingles(palabra_es):
    """
    Traduce una palabra del español al inglés en minúsculas.
    Devuelve una tupla: (traduccion, mensaje_error)
    """
    try:
        translated = translator.translate(palabra_es, src="es", dest="en")
        return limpiar_texto(translated.text), None
    except Exception as e:
        return None, f"⚠️ Error al traducir '{palabra_es}': {e}"


def comparar_respuestas(dicho, esperado):
    """Compara la pronunciación reconocida con la traducción esperada."""
    if not dicho or not esperado:
        return False

    if dicho == esperado:
        return True

    # Evita fallos injustos si aparece un artículo al inicio ('a cat' vs 'cat')
    for articulo in ("the ", "a ", "an "):
        if dicho.removeprefix(articulo) == esperado.removeprefix(articulo):
            return True

    return False


def obtener_pista(palabra_es):
    """Devuelve una pista de la traducción en inglés (ej: 'c _ _ (3 letras)')."""
    esperado, error = traducir_a_ingles(palabra_es)
    if error or not esperado:
        return "⚠️ No se pudo generar pista ahora."

    oculta = esperado[0] + " " + " ".join("_" if c != " " else " " for c in esperado[1:])
    return f"💡 Pista: {oculta} ({len(esperado)} letras)"


def verificar_pronunciacion(palabra_es, duracion=4):
    """
    Flujo completo compatible con consola y Tkinter:
    traducir -> grabar voz -> transcribir -> comparar.

    Devuelve un diccionario:
        {
            "correcto": bool,
            "dicho": str | None,
            "esperado": str | None,
            "mensaje": str
        }
    """
    esperado, error_trad = traducir_a_ingles(palabra_es)
    if error_trad:
        return {
            "correcto": False,
            "dicho": None,
            "esperado": None,
            "mensaje": error_trad
        }

    grabar_audio(duracion=duracion)
    dicho, error_voz = reconocer_voz()
    if error_voz:
        return {
            "correcto": False,
            "dicho": None,
            "esperado": esperado,
            "mensaje": error_voz
        }

    es_correcto = comparar_respuestas(dicho, esperado)
    if es_correcto:
        mensaje = f"🎉 ¡Correcto! Dijiste '{dicho}'."
    else:
        mensaje = f"❌ Dijiste '{dicho}'. La respuesta correcta era '{esperado}'."

    return {
        "correcto": es_correcto,
        "dicho": dicho,
        "esperado": esperado,
        "mensaje": mensaje
    }


# Prueba individual de tu módulo en consola (no se ejecuta cuando juego.py lo importa)
if __name__ == "__main__":
    print("=== PRUEBA DE VOZ Y TRADUCCIÓN ===")
    palabra = "gato"
    print(f"📌 Palabra en español: {palabra}")
    print(obtener_pista(palabra))
    input("Presiona ENTER y pronuncia la traducción en inglés (4 s)...")

    resultado = verificar_pronunciacion(palabra, duracion=4)
    print(resultado["mensaje"])
