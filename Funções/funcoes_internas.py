Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #funções internas
>>> #bibliotecas incorporadas no python
>>> #que executam calculos e tarefas e estão prontas para usar
>>> 
>>> #len retorna o tamanho do objeto
>>> len("monty")
5
>>> 
>>> #str recebe um objeto e retorna um novo objeto do tipo str
>>> str(100)
'100'
>>> 
>>> #int recebe um objeto e retorna um novo valor integer
>>> int("1")
1
>>> 
>>> #float recebe um valor e retorna um valor do tipo float
>>> float(100)
100.0
>>> 
>>> #str pode aceitar a maioria dos objetos como parametros
>>> # mas a função int só pode aceitar ums string com um número ou um objeto de ponto flutuante
>>> #e o float só pode aceitar uma string com um número ou um objeto integer
>>> int("110")
110
>>> int(20.54)
20
>>> float("16.4")
16.4
>>> float(99)
99.0
>>> 
>>> int("price")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    int("price")
ValueError: invalid literal for int() with base 10: 'price'
