#encurtando o código

n = input("digite um número:")
n = int(n)

if n % 2 == 0:
    print("n é par")
else:
    print("n é impar")

n = input("digite um número:")
n = int(n)
if n % 2 == 0:
    print("n é par")
else:
    print("n é impar")

n = input("digite um número:")
n = int(n)
if n % 2 == 0:
    print("n é par")
else:
    print("n é impar")
    
#esse mesmo código pode ser executado sem
#a necessidade de repetir o mesmo código 3 vezes

def even_odd():
    n = input("Digite um número:")
    n = int(n)
    if n % 2 == 0:
        print("n é par")
    else:
        print("n é impar")
even_odd()
even_odd()
even_odd()
