#Se crea la funcion
def saludar(nombre):
    print ("Hola "+nombre)

def sumar(numero1,numero2):
    return numero1 + numero2

def parOImpar(resultado):
    if(resultado % 2 == 0):
        print("Numero es par")
    else:
        print("Numero es impar")
        
#Invocar
#saludar("Javier")
resultado = sumar(8,5)
parOImpar(resultado)
print(resultado)



