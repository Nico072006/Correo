from tkinter import *

raiz=Tk()
raiz.title("Mi ventana")
raiz.iconbitmap('Icono.ico')
raiz.resizable(0,0)
raiz.geometry('500x250')
raiz.config(bg='black')

#Frame
miFrame=Frame()
miFrame.pack()
miFrame.pack(side='right',anchor='s')
miFrame.pack(fill='both',expand=True)
miFrame.config(bd=30)
miFrame.config(relief='flat')
miFrame.config(bg='green')
miFrame.config(cursor='spraycan')
miFrame.config(width='350',height='200')
raiz.mainloop()
