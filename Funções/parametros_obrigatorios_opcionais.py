#parametros
#funcções podem aceitar dois tipos de parametros: obrigatorios e opcionais
#parametros obrigatorios são os foram vistos ate agora+. Quando um usuario
#chama uma função, ele precisa passar todos os parametros ou o python lançara uma exceção

#parametros opcionais: permite que o chamador da funçõa passe um parametro
#se necessario, porem ele não é obrigatorio

def f(x=2):
    return x**x
print(f())
print(f(4))

#vc pode definir parametros obrigatorios e opcionais na mesma função
#mas deve definir os parametros obrigatorios primeiro

def add_it(x, y=10):
    return x + y
result = add_it(2)
print(result)
