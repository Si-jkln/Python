home = "America"
if home == "America":
    print("Hello America")
else:
    print("Hello Word")

#você pode usar uma instrução if autônoma

home = "America"
if home == "America":
    print("Hello America")


#vc pode ter varias instruções if em sequencia

x = 2
if x == 2:
    print("O número é 2")
if x % 2 == 0:
    print("Este número é par")
if x % 2 != 0:
    print("Este número é impar")

#vc também pode aninham o if (por um dentro do outro)

x = 10
y = 11
if x == 10:
    if y == 11:
        print(x + y)


#vc também pode usar a abreviação elif.
#Intruções elif podem ser adicionadas sem restrições a
#uma intrução if-else para permitir que ela tome mais decisões

home = "Tailandia"
if home == "Japão":
    print("Olá, Japão")
elif home == "Tailandia":
    print("Olá, Tailandia")
elif home == "India":
    print("Olá, India")
elif home == "China":
    print("Olá, China")
else:
    print("Hello Word")



#vc também pode ter varioas instruções if else em sequencia
x = 100
if x == 10:
    print("10!")
elif x == 20:
    print("20!")
else:
    print("Eu não sei")

if x == 100:
    print("x é 100")

if x % 2 == 0:
    print("X é impar")
else:
    print("X é par")























