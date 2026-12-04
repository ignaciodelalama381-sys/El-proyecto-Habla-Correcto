# El-proyecto-Habla-Correcto
VERDE = "\033[92m"
AMARILLO = "\033[93m"
ROJO = "\033[91m"
RESET = "\033[0m"

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

print("""

         H A B L A   C O R R E C T O

""")
print("¡Bienvenido al juego de pronunciación en inglés!\n")
print("INSTRUCCIONES:")
print("   1. Selecciona un nivel de dificultad.")
print("   2. Verás una palabra en español.")
print("   3. Pronuncia su traducción al inglés.")
print("   4. ¡Tienes 3 vidas! Si cometes 3 errores, termina el juego.\n")

while True:
    print("Elige tu dificultad:")
    print(f"   [1] {VERDE}Fácil{RESET}")
    print(f"   [2] {AMARILLO}Medio{RESET}")
    print(f"   [3] {ROJO}Difícil{RESET}")
    
    opcion = input("\nEscribe el número o el nombre del nivel: ").strip().lower()

    if opcion in ["1", "facil", "fácil"]:
        nivel = "facil"
        break
    elif opcion in ["2", "medio"]:
        nivel = "medio"
        break
    elif opcion in ["3", "dificil", "difícil"]:
        nivel = "dificil"
        break
    else:
        print("Opción incorrecta. Intenta de nuevo.\n")

palabras_elegidas = words_by_level[nivel]

print(f"\nDificultad seleccionada: {nivel.upper()}")
print("¡Todo listo para comenzar!\n")
