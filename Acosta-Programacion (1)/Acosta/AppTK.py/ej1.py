import tkinter as tk

ventana = tk.Tk()
ventana.title("apptkinter")
ventana.geometry("300x350")
ventana.resizable(False, False)

etiqueta = tk.Label(ventana, text="ingresa nombre: ")
etiqueta.pack()
Ingreso_nombre = tk.Entry(ventana)
Ingreso_nombre.pack()

def Saludar():
    nombre = Ingreso_nombre.get()
    saludo.config(text=f'Hola {nombre} saludo')

boton = tk.Button(ventana, text="saludar",bg= "gold",command=Saludar)
boton.pack()

saludo = tk.Label(ventana)
saludo.pack()
ventana.mainloop()