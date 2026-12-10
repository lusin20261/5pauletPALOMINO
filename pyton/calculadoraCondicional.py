print("======================================")
print("    calculadora   la mejor no es      ")
print("======================================")

while True:
    print("")
    print("¿que operacion quieres realizar bro")
    print("1)sumar")
    print("2)restar")
    print("3)multiplicar")
    print("4)division")
    print("5)potencia")
    print("6)radicacion")
    print("7)salir")
    print("--------------------")

    opcion = input("elige una opcion bro")

    if opcion == "1":
        num1 = input("ingresa el numero que quieras bro ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero bro:")
        num2 = int(num2)
        print("el resultado de la suma es:",num1 + num2)

    elif opcion == "2": 
        num1 = input("ingresa el primer numero brooo:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la resta es",num1-num2)

    elif opcion == "3":
        num1 = input("ingresa el primer numero bro:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero brooooooooooooooooooo:")
        num2 = int(num2)
        print("el resultado de la multiplicacin es",num1 * num2)

    elif opcion == "4":
        num1 = input("ingresa el priumer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la divisioooooon",num1 / num2)

    elif opcion == "5":
        num1 = input("ingresa el primr numero:")
        num1 = int(num1)
        num2 = input("ingrasa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la potencia es:",num1**num2 )

    elif opcion == "6":

        num1 = input("ingresa el primer numero :")   
        num2 = int (num1)
        num1 = input ("ingresa el segundo numero:")
        num2 = int (num2)
        print("el resultafo de la raiz es :", num1**(1/num2))

    elif opcion == "7" :
        print("¡Grracias po usar esta calculadora brooo!") 
        break

    else:
        print("opcion incorrectaaa")



print("=======================")   
print("   gracias bro         ")   
print("=======================")  
        
    

        

    

