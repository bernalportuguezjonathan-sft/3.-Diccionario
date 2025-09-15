dic = {1: "Lunes", 2: "Martes", 3: "Miercoles", 4: "Jueves", 5: "Viernes", 6: "Sábado", 7: "Domingo"}
num = int(input("Ingrese un numero (1-7): "))
print("Dia:", dic.get(num, "Numero invalido"))
#Jonathan Bernal Portuguez