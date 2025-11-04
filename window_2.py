from tkinter import *
from tkinter import ttk

raiz = Tk()
raiz.title("Ejemplo de pestañas con Ctrl+Tab")

def Next(event=None):
    current = notebook.index(notebook.select())
    total = len(notebook.tabs())
    next_tab = (current + 1) % total
    notebook.select(next_tab)

def Previous(event=None):
    current = notebook.index(notebook.select())
    total = len(notebook.tabs())
    prev_tab = (current - 1) % total
    notebook.select(prev_tab)

# Crear el Notebook
notebook = ttk.Notebook(raiz)
notebook.pack(expand=True, fill='both')

# Crear pestañas
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)

notebook.add(tab1, text="Tab 1")
notebook.add(tab2, text="Tab 2")
notebook.add(tab3, text="Tab 3")

Label(tab1, text="Text 1").pack(pady=10)
Label(tab2, text="Text 2").pack(pady=10)
Label(tab3, text="Text 3").pack(pady=10)

# Botones
Button(raiz, text="Previous", command=Previous).pack(side='left', padx=10, pady=5)
Button(raiz, text="Next", command=Next).pack(side='right', padx=10, pady=5)

# Atajos de teclado
raiz.bind('<Control-Tab>', Next)
raiz.bind('<Control-Shift-Tab>', Previous)

raiz.mainloop()
