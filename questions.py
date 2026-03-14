import random

categorias = {"Python":[
    "python",
    "programa",
    "variable",
    "funcion",
    "bucle",
],
"Tipos de datos":[
    "cadena",
    "entero",
    "lista",
]
}
correcta = True

print("Categorias disponibles: ")
category_names = list(categorias.keys())
for i, name in enumerate(category_names,start=1):
    print(f"{i}. {name}")

while correcta:
    elegida = input("Elegi la categoria: ")
    if elegida.isdigit() and 1 <= int(elegida) <= len(categorias):
        elegida = category_names[int(elegida)-1]
        break
    print("Opcion invalida ingresa un numero de la lista")

words= random.sample(categorias[elegida],len(categorias[elegida]))
word_index = 0

while word_index < len(words):
    word = words[word_index]
    word_index += 1

    guessed = []
    attempts = 6
    puntaje = 6

    print("¡Bienvenido al Ahorcado!")
    print()

    while attempts > 0:
        # Mostrar progreso: letras adivinadas y guiones para las que faltan
        progress = ""
        for letter in word:
            if letter in guessed:
                progress += letter + " "
            else:
                progress += "_ "
        print(progress)

        # Verificar si el jugador ya adivinó la palabra completa
        if "_" not in progress:
            print("¡Ganaste!")
            print("tu puntaje es: ", puntaje)
            break

        print(f"Intentos restantes: {attempts}")
        print(f"Letras usadas: {', '.join(guessed)}")
        letter = input("Ingresá una letra: ")
        if len(letter) !=1 or not letter.isalpha():
            print("Entrada no valida")
            continue
        if letter in guessed :
            print("Ya usaste esa letra.")
        elif letter in word:
            guessed.append(letter)
            print("¡Bien! Esa letra está en la palabra.")
        else:
            guessed.append(letter)
            attempts -= 1
            puntaje -= 1
            print("Esa letra no está en la palabra.")
        print()

    else:
        print(f"¡Perdiste! La palabra era: {word}")
        print(f"tu puntaje es: {puntaje}")

    if word_index < len(words):
        again = input("¿Querés jugar otra ronda?(s/n) :").strip().lower()
        if again != "s":
            break
        else:
            print("Jugaste todas las palabras de esta categoria")