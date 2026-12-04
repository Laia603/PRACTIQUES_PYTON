
from tkinter import *

ventana = Tk()
ventana.title("Formulari d'usuari")
ventana.config(bg="lightyellow")

pantalla = Frame(ventana, width=500, height=300, bg="white")
pantalla.pack(padx=10, pady=10)

Label(
    pantalla,
    text="Usuari:",
    font=("Arial", 12, "bold"),
    fg="blue"
).grid(row=0, column=0, sticky="w", padx=5, pady=5)

Entry(
    pantalla,
    bg="lightcyan",
    bd=3,
    font=("Arial", 12)
).grid(row=0, column=1, padx=5, pady=5)

Label(
    pantalla,
    text="Correu:",
    font=("Arial", 12, "bold"),
    fg="green"
).grid(row=1, column=0, sticky="w", padx=5, pady=5)

Entry(
    pantalla,
    bg="lightgreen",
    bd=3,
    font=("Arial", 12),
    justify="left"
).grid(row=1, column=1, padx=5, pady=5)

Label(
    pantalla,
    text="Contrasenya:",
    font=("Arial", 12, "bold"),
    fg="red"
).grid(row=2, column=0, sticky="w", padx=5, pady=5)

Entry(
    pantalla,
    bg="mistyrose",
    bd=3,
    font=("Arial", 12),
    show="*"
).grid(row=2, column=1, padx=5, pady=5)

Label(
    pantalla,
    text="Comentaris:",
    font=("Arial", 12, "bold")
).grid(row=3, column=0, sticky="w", padx=5, pady=5)

Entry(
    pantalla,
    bg="lightgray",
    bd=3,
    font=("Arial", 12)
).grid(row=3, column=1, padx=5, pady=5)

ventana.mainloop()