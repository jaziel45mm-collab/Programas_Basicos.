# Pedimos los datos del salario bruto, porcentaje de impuestos y deducciones
salario_bruto = float(input("Salario bruto: "))
porcentaje = float(input("% impuestos: "))
deducciones = float(input("Deducciones: "))

# Calculamos el monto correspondiente a los impuestos
impuesto = salario_bruto * (porcentaje / 100)

# Calculamos el salario neto restando impuestos y deducciones
salario_neto = salario_bruto - impuesto - deducciones

# Mostramos el salario neto final
print("Salario neto:", salario_neto)
