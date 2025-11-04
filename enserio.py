from tkinter import *

raiz=Tk()
barra=Menu(raiz)
raiz.config(menu=barra)
etiquete=Menu(barra,tearoff=0)
etiquete.add_command(label='Nuevo')
etiquete.add_command(label='Antiguo')
etiquete.add_command(label='Reciente')
etiquete.add_command(label='Futuro')

barra.add_cascade(label='Archivo',menu=etiquete)


"""
raiz.title('Proyecto 1')

miFrame=Frame()
miFrame.pack()
miFrame.config(width='350',height='250')

#Labels 

miLabel=Label(miFrame,text='Hola')
miLabel.place(x=100,y=150)
miLabel.config(fg='green',font=('Comic Sans Ms',15))
miImag=PhotoImage(file='Maybrith.png')
miLabel2=Label(miFrame,image=miImag)
miLabel2.place(x=5,y=10)
"""

mititulo=Label(raiz, text='Titulo',font=('Comic Sans Ms',15))
mititulo.pack()

miFrame=Frame(raiz,width=600,height=400)
miFrame.pack()




Texto=Entry(miFrame)
Texto.grid(row=0,column=2,padx=5,pady=4)
Texto.config( fg='orange',justify='center')
Letras=Label(miFrame,text='Usuario')
Letras.grid(row=0,column=1,padx=5,pady=4)




Letras.config( fg='black',justify='center')


Texto1=Entry(miFrame)
Texto1.grid(row=1,column=2,padx=6,pady=4)
Texto1.config(fg='orange',justify='center')
Letras1=Label(miFrame,text='Contraseña')
Letras1.grid(row=1,column=1,padx=5,pady=4)
Letras1.config( fg='black',justify='center')


Texto2=Entry(miFrame)
Texto2.grid(row=2,column=2,padx=7,pady=4)
Texto2.config(fg='orange',justify='center')
Letras2=Label(miFrame,text='Email')
Letras2.grid(row=2,column=1,padx=5,pady=4)
Letras2.config( fg='black',justify='center')


option=IntVar()
R1=Radiobutton(raiz,text='M',variable=option,value=1).pack()
R2=Radiobutton(raiz,text='F',variable=option,value=2).pack()


Texto4=Entry(miFrame)
Texto4.grid(row=4,column=2,padx=9,pady=4)
Texto4.config(fg='orange',justify='center')
Letras4=Label(miFrame,text='Direccion')
Letras4.grid(row=4,column=1,padx=5,pady=4)
Letras4.config( fg='black',justify='center')


t=IntVar()
m=IntVar()
n=IntVar()


check1=Checkbutton(raiz,text='Mañana',variable=n,onvalue=1,offvalue=0).pack()
check2=Checkbutton(raiz,text='Tarde',variable=t,onvalue=2,offvalue=0).pack()
check3=Checkbutton(raiz,text='Noche',variable=m,onvalue=3,offvalue=0).pack()


def Envio():
    pass
Boton1=Button(raiz,text='Enviar',command=Envio)
Boton1.pack()
raiz.mainloop()



raiz.mainloop()