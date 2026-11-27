registro_de_gastos = []
def agregar_gasto(gasto):
    registro_de_gastos.append(gasto)
def gasto_total():
    return sum(i["gastado"] for i in registro_de_gastos)

while True:
    concepto_de_gasto = input("Ingrese el concepto de gasto: ")

    categoria_de_gasto = input("Ingrese la categoría de gasto (transporte, alimento, renta, otros):").strip().lower()
    
    
    while True:
        try:
            monto_gastado = float(input("Ingrese el monto gastado: "))
            if monto_gastado <=0:
                print("El monto gastado debe ser mayor a cero. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("error en la captura de datos, por favor ingresa números, no letras.")
    
    
    gasto = {"concepto": concepto_de_gasto, 
        "categoria": categoria_de_gasto, 
        "gastado": monto_gastado}
    
    agregar_gasto(gasto)
    print("gasto registrado:",gasto)

    continuar =input("deseas agregar otro gasto? (si/no):")    
    if continuar.lower() != "si":
            break

print("\nLista de gastos registrados")
for i, gasto in enumerate(registro_de_gastos, start=1):
    print(
    f"{i}. Concepto: {gasto['concepto']} | "
    f"Categoría: {gasto['categoria']} | "
    f"Monto: ${gasto['gastado']:.2f}"
        )
seleccion_de_busqueda = (
        input("si desea filtrar por categoría, favor de ingresarla (transporte, alimento, renta, otros): ")
        .strip()
        .lower()
)
resultado_de_busqueda = [gasto for gasto in registro_de_gastos if gasto["categoria"] == seleccion_de_busqueda
]
print(f"\nGastos en '{seleccion_de_busqueda}':")
for i, gasto in enumerate(resultado_de_busqueda, start=1):
    print(
        f"{i}. Concepto: {gasto['concepto']} | "
        f"Monto: ${gasto['gastado']:.2f}"
        )
suma_de_gastos = {}
for gasto in registro_de_gastos:
    cat = gasto["categoria"].strip().lower()
    if cat in suma_de_gastos:
        suma_de_gastos[cat] = suma_de_gastos[cat] + gasto["gastado"]
    else:
        suma_de_gastos[cat] = gasto["gastado"]
print("\nResumen General de Gastos")
print(f"Gasto total acumulado: ${gasto_total():.2f}")
    
    