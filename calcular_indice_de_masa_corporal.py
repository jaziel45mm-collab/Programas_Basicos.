# Pedimos el peso en kilogramos y la altura en metros
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

# Calculamos el IMC dividiendo el peso entre la altura al cuadrado
imc = peso / (altura ** 2)

# Mostramos el IMC calculado
print("Su IMC es:", imc)
