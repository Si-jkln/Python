Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#criando lista vazia com a função LIST
fruta = list()
fruta
[]
#vc pode usar colchetes
fruta = []
fruta
[]
#vc pode criar uma lista ja contendo itens usando a segunda sintaxe, e separar os itens por virgula
fruta = ["maça", "laranja", "pera"]
fruta
['maça', 'laranja', 'pera']
#para adicionar um item no final da lista basta usar o metodo APPEND
fruta.append("banana")
fruta.append("pessego")
fruta
['maça', 'laranja', 'pera', 'banana', 'pessego']
#vc pode armazenar qualquer coisa em uma lista, elas não tem restrições
random = []
random.append(true)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    random.append(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
random.appendo(True)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    random.appendo(True)
AttributeError: 'list' object has no attribute 'appendo'. Did you mean: 'append'?
random.append(True)
random.append(100)
random.append(1.1)
random.append("hello")
random
[True, 100, 1.1, 'hello']









#buscando itens pelo seu indice (iteraveis)
fruta = ["maça", "laranja", "pera"]
fruta[0]
'maça'
fruta[1]
'laranja'
fruta[2]
'pera'
#se vc tentar acessar um índice que não existe o python lançara uma exceção
fruta[4]
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    fruta[4]
IndexError: list index out of range
>>> 
>>> 
>>> #listas mutavies
>>> cores = ["azul", "verde", "amarelo"]
>>> cores
['azul', 'verde', 'amarelo']
>>> cores[2] = "vermelho"
>>> cores
['azul', 'verde', 'vermelho']
>>> #para remover o ultimo item da lista use o metodo POP
>>> cores = ["azul", "verde", "amarelo"]
>>> cores
['azul', 'verde', 'amarelo']
>>> item = cores.pop()
>>> item
'amarelo'
>>> cores
['azul', 'verde']
>>> 
>>> #é possivel juntar duas listas usando o sinal de soma +
>>> cores1 = ["azul", "verde", "amarelo"]
>>> cores2 = ["laranja", "rosa", "preto"]
>>> cores1 + cores2
['azul', 'verde', 'amarelo', 'laranja', 'rosa', 'preto']
>>> 
>>> #podemos verificar se um item existe em uma lista com a palavra-chave IN
>>> cores = ["azul", "verde", "amarelo"]
>>> "verde" in cores
True
>>> # a palavra-chave not verifica se um item NÃO existe em uma lista
>>> cores = ["azul", "verde", "amarelo"]
>>> "preto" not in cores
True
>>> 
>>> #vc pode saber o tamanho de uma lista(o número de itens que ela possui) coma função LEN
>>> len(cores)
3
