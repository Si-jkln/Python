#escorpo: referencia a parte do programa que pode ler e gravar a variavel
#escorpo global: podera ser lida ou gravada de qualquer lugar do seu programa
#escorpo local: só podera le-la ou grava-la na função( ou na classe) dentro
#dentro da qual ela foi definida

#variaveis não defidindas dentro da função, sendo assim possivel acessa-las
#de qualquer lugar

x = 1
y = 2
z = 3

def f():
    print(x)
    print(y)
    print(z)
f()

#variais definidas dentro da função, não sendo possivel acessa-las fora da função
#e ao tentar gerará um erro
#obs: dessa forma não ira dar erro pois o exercicio a cima não deixa
def f():
    x = 1
    y = 2
    z = 3
    
print(x)
print(y)
print(z)
    
#se vc definir as variaveis dentro da função ela funcionará
def f():
    x = 1
    y = 2
    z = 3
    print(x)
    print(y)
    print(z)

f()


#se uma variavel for definida dentro de uma função, sera como tentar usar
#uma varaivel que ainda não foi definida
#teste sem as 3 primeiras variveis para dar certo
if x > 100:
    print("x é > 100")


#vc pode atribuir o valor de uma variavel global de qualquer lugar
#mas atribuir uma variavel global dentro de um escopp local
#demanda uma etapa adicional.
# vc precisa uar explicitamente a palavra-chave GLOBAL, seguida da variavel
#que deseja alterar
x = 100
def f ():
    global x
    x += 1
    print(x)
f()












