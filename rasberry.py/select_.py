import sqlite3

connection = sqlite3.connect("db.sqlite")

cursor = connection.cursor()

command= "SELECT * FROM User WHERE login = ? AND password = ?"
data=("admin","123")


cursor.execute(command, data)
user = cursor.fetchone()

conn.close()

if user:
    return redirect("/")
return "Invalid login"
