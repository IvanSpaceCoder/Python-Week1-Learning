planetas = {
    "Marte": {"M": 6.4171e23, "R": 3389.5e3
},
    "Saturno": {"M": 5.6834e26, "R": 58232e3},
    "Jupiter": {"M": 1.8982e27, "R": 69911e3},
    "Venus": {"M": 4.8675e24, "R": 6051.8e3},
    "Mercurio": {"M": 3.3011e23, "R": 2439.7e3},
} 

planeta_elegido = input("Escribe un planeta: ").capitalize()
if planeta_elegido in planetas:
    datos = planetas[planeta_elegido]
    masa = datos["M"]
    radio = datos["R"]

    print(f"Planeta: {planeta_elegido}")
    print(f" Masa: {masa} kg")
    print(f" Radio: {radio} km\n")
    velocidad_escape = (2 * 6.67430e-11 * masa / radio)**0.5 / 1000
    print(f"Su velocidad de escape es de: {velocidad_escape:.2f} km/s")

Pregunta = input("Quieres ahora ver la velocidad para orbitarlo? ").capitalize()
if Pregunta == "Si":
    velocidad_orbital = (6.67430e-11 * masa / radio)**0.5 / 1000
    print(f"La velocidad orbital alrededor de {planeta_elegido} es de: {velocidad_orbital:.2f} km/s")