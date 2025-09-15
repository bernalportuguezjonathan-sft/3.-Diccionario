dic = {"suma": "+", "resta": "-", "multi": "*", "div": "/"}
print(dic)

a = int(input("Primer numero: "))
b = int(input("Segundo numero: "))
op = input("Elige operacion (suma, resta, multi, div): ")

if op == "suma":
    print("Resultado:", a+b)
elif op == "resta":
    print("Resultado:", a-b)
elif op == "multi":
    print("Resultado:", a*b)
elif op == "div":
    print("Resultado:", a/b if b!=0 else "Error: division por cero")
#Jonathan Bernal Portuguez