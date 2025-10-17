# estrutura da criação de uma função
# def [nome_função] ([parametros]):
#   [definição_função]

def f(x):
    return x * 2
result = f(2)
print(result)

#existe a possibilidade de salvar o resultado que a função retorna dentro de uma
# variavel

def f(x):
    return x + 1

z = f(4)

if z == 5:
    print("z é 5")
else:
    print("z não é 5")

# para a função ter mais de um parametro vc deve separar os parametros por virgula

def f(x, y, z):
    return x + y + z

result = f(1, 2, 3)
print(result)

# uma função não precisa incluir uma instrução RETURN
#Se não tiver o return ele retornará NONE

def f():
    z = 1 + 1

result = f()
print(result)
