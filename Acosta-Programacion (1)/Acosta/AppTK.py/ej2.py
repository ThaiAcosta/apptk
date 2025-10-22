import tkinter as tk

ventana = tk.Tk()
ventana.title("Cocodridi")
ventana.geometry("300x500")
ventana.resizable(False, False)

frame1 = tk.Frame(ventana, bg="pink", width=300, height=500, bd=5, relief="groove")
frame1.pack()

usuario_correcto = "admin"
clave_correcta = "1234"

def bienvenida():
    usuario = Ingreso_usuario.get()
    contrasenia = Ingreso_contraseña.get()

    if usuario == usuario_correcto and contrasenia == clave_correcta:
        bienvenido.config(text=f'Hola, has ingresado con exito')
    else:
        bienvenido.config(text=f'error, contraseña o usuario incorrecto')
        
etiqueta = tk.Label(frame1, text="ingresa usuario: ", bg="pink")
etiqueta.pack(pady=20)
Ingreso_usuario = tk.Entry(frame1)
Ingreso_usuario.pack()

etiqueta = tk.Label(frame1, text="ingresa contraseña: ",bg="pink")
etiqueta.pack(pady=20)
Ingreso_contraseña = tk.Entry(frame1)
Ingreso_contraseña.pack(pady=20)

boton = tk.Button(frame1, text="Ingresar",bg= "green",command=bienvenida)
boton.pack()

bienvenido = tk.Label(frame1)
bienvenido.pack()

ventana.mainloop()