try:
    total = int(input("Costo total: "))
    porcentaje = float(input("Porcentaje de propina: "))

    propina = total * porcentaje / 100
    
    print(f"===== B O L E T A ===== \nTotal : {total} \nPropina (%{porcentaje}) : {propina} \nTotal + propina : {total + propina}")

except ValueError:
    print("Error: El valor ingresado no concuerda con el valor requerido.")