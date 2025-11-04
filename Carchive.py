from tkinter import *
from tkinter import filedialog

raiz = Tk()
raiz.geometry("300x200")
raiz.title("Abrir imágenes")

def open():
    fichero = filedialog.askopenfilename(
        title='Open',
        initialdir=r"C:\Users\APRENDIZ\Desktop\5",
        filetypes=(("Imagenes", ".jpg *"), ("Todos los archivos", "*.*"))
    )
    print(fichero)  # Muestra la ruta seleccionada en consola

Button(raiz, text="Open", command=open).pack(pady=50)

raiz.mainloop()
