temperatura = float(input("Digite a temperatura: "))

if temperatura < 0:
    print("Temperatura abaixo de zero! Cuidado com o congelamento.")
else:
    if temperatura < 15:
        print("Frio intenso no laboratório.")
    else:
        if temperatura < 25:
            print("Temperatura agradável.")
        else:
            print("Temperatura alta! Ligar sistema de refrigeração.")