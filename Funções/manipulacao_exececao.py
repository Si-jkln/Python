#manipulação de exeções
#a = input("digite um número:")
#b  = input("digite um número:")
#a = int(a)
#b = int(b)
#print (a/b)
#o código parece funcionar, mas se o usuario por zero na viariavel B
#o python dara uma exceção "ZeroDivisionError: division by zero"
# vc não pode confiar que o usuario simplesmente não irá por Zero
#por isso usamos o TRY e o EXCEPT para a manupulação de exceções
#o progrma também dará erro se o usuario inserir uma string que o python não possa converter para inteiro

try:
    a = input("digite um número:")
    b  = input("digite um número:")
    a = int(a)
    b = int(b)
    print(a/b)
except (ZeroDivisionError,
        ValueError):
    print("Input invalido")
    
# uma variavel definida em uma instrução try não deve ser usada em uma instrução except, pq uma except pode ocorrer
#antes de a variavel ser definida
try:
    10/0
    c = "eu nunca fui definida"
except ZeroDivisionError:
    print(c)
