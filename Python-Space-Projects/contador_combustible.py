import time
combustible = 100
velocidad = 10

while combustible > 0:
    combustible = combustible - 5
    velocidad += 2 
    print("Combustible:", combustible, "| Velocidad:", velocidad)
    time.sleep(0.5)

print("\n¡Motores apagados! Velocidad final:", velocidad, "m/s")