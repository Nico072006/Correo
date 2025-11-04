import sqlite3 
miConex=sqlite3.connect("BRAYITAN_HP")
miCurso=miConex.cursor()
miCurso.execute(" SELECT * FROM  Bolas WHERE Precio=2")

Varios=miCurso.fetchall()
print(Varios)
miCurso.execute("UPDATE Bolas SET Seccion='OTRO' WHERE Precio=2 ")
print(Varios)
miCurso.execute("DELETE FROM Bolas WHERE Precio=2 ")
print(Varios)
miConex.commit()
miConex.close()