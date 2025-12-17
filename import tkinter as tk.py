import tkinter as tk
from tkinter import ttk

def calcular_longs(long_inicial, apalancamiento, iteraciones):
    resultados = []

    longs = [long_inicial]

    for i in range(iteraciones):
        promedio = sum(longs) / len(longs)
        liquidacion = promedio * (1 - (1 / apalancamiento))

        resultados.append((
            i + 1,
            round(longs[-1], 6),
            round(promedio, 6),
            round(liquidacion, 6)
        ))

        longs.append(liquidacion)

    return resultados


def mostrar_tabla(resultados, apalancamiento):
    root = tk.Tk()
    root.title(f"Simulación de Longs y Liquidaciones con Apalancamiento x{apalancamiento}")

    tree = ttk.Treeview(
        root,
        columns=("n", "Long", "Promedio", "Liquidación"),
        show="headings"
    )

    tree.heading("n", text="Iteración")
    tree.heading("Long", text="Precio de Entrada (Long)")
    tree.heading("Promedio", text="Promedio Acumulado")
    tree.heading("Liquidación", text="Liquidación")

    tree.column("n", width=50, anchor="center")
    tree.column("Long", anchor="center")
    tree.column("Promedio", anchor="center")
    tree.column("Liquidación", anchor="center")

    for fila in resultados:
        tree.insert("", "end", values=fila)

    tree.pack(expand=True, fill="both")

    root.mainloop()

# ====== PARÁMETROS ======
long_inicial = 0.028303      # cualquier número
apalancamiento = 25       # apalancamiento deseado
iteraciones = 100          # número de longs

# ====== EJECUCIÓN ======
resultados = calcular_longs(long_inicial, apalancamiento, iteraciones)
mostrar_tabla(resultados, apalancamiento)
