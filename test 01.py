Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print"Hello World"
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
>>> print ("Hello World")
Hello World
>>> name
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    name
NameError: name 'name' is not defined
+
>>> name = "Luqueta"
>>> Age = "24"
>>> Weight = "87,3"
>>> 
>>> print (name, Age, Weight)
Luqueta 24 87,3
>>> name = input("What`s your name?")
What`s your name? Luqueta
>>> age = input("How old are you?")
How old are you? 24
>>> weight =(" What`s your weight?")
>>> weight input=(" What`s your weight?")
SyntaxError: invalid syntax
>>> weight = input("what`s your weight?")
what`s your weight? 87,3
>>> print(name, age, weight)
 Luqueta  24  87,3
