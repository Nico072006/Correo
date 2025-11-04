from tkinter import * 
from tkinter import messagebox


raiz=Tk()
def window():
    messagebox.showinfo("Window","window information")
def alert():
    messagebox.showinfo("Alert","careful")
def close():
    worth=messagebox.askokcancel("New","New")
    if worth:
        raiz.destroy()
def Cerrar():
    worth=messagebox.askretrycancel("Exit","Exit?")
    if worth:
        raiz.destroy()


navigation_bar=Menu(raiz)
raiz.config(menu=navigation_bar,width=400,height=400)
archive=Menu(navigation_bar,tearoff=0)
archive.add_command(label="New",command=close)
archive.add_command(label="Delete",command=alert)
archive.add_command(label="Choose",command=window)
archive.add_separator()
archive.add_command(label="Exit",command=Cerrar)

edit=Menu(navigation_bar)
tools=Menu(navigation_bar)
help=Menu(navigation_bar)
navigation_bar.add_cascade(label="Archive",menu=archive)
navigation_bar.add_cascade(label="Edit",menu=edit)
navigation_bar.add_cascade(label="Tools",menu=tools)
navigation_bar.add_cascade(label="Help",menu=help)


raiz.mainloop()