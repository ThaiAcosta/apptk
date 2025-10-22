import tkinter as tk

ventana = tk.Tk()
ventana.title("Cocodridi")
ventana.geometry("300x500")
ventana.resizable(False, False)

usuario_correcto = "admin"
clave_correcta = "1234"

def bienvenida():
    usuario = Ingreso_usuario.get()
    contrasenia = Ingreso_contraseña.get()

    if usuario == usuario_correcto and contrasenia == clave_correcta:
        bienvenido.config(text=f'Hola, has ingresado con exito')
    else:
        bienvenido.config(text=f'error, contraseña o usuario incorrecto')
        
etiqueta = tk.Label(ventana, text="ingresa usuario: ")
etiqueta.pack()
Ingreso_usuario = tk.Entry(ventana)
Ingreso_usuario.pack()

etiqueta = tk.Label(ventana, text="ingresa contraseña: ")
etiqueta.pack()
Ingreso_contraseña = tk.Entry(ventana)
Ingreso_contraseña.pack()

boton = tk.Button(ventana, text="Ingresar",bg= "green",command=bienvenida)
boton.pack()

bienvenido = tk.Label(ventana)
bienvenido.pack()

ventana.mainloop()