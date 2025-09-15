dic = {"USD": 4000, "EUR": 4500, "MXN": 250}
moneda = input("Ingrese codigo de moneda (USD, EUR, MXN): ")
print("Tasa en pesos colombianos:", dic.get(moneda, "No registrada"))
#Jonathan Bernal Portuguez