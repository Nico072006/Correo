import sqlite3 
miConex=sqlite3.connect("BRAYITAN_HP")
miCurso=miConex.cursor()
miCurso.execute('''
    CREATE TABLE Bolas(
        Id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre VARCHAR(10),
        Precio INT(5),
        Seccion VARCHAR (10)
    )
''')

productos=[
    ("Canicas",7,"Estante"),
    ("Golf",3,"Repiza"),
    ("Pin",2,"Bolsillo")
]
miCurso.executemany("INSERT INTO  Bolas VALUES (Null,?,?,?)",productos)
miConex.commit()
miConex.close()