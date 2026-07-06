import sqlite3
import os

klasor = os.path.dirname(__file__)
db_yolu = os.path.join(klasor, "chinook.db")

connection = sqlite3.connect(db_yolu)

cursor = connection.cursor()

sql = "INSERT INTO genres(name) VALUES('macera')"

cursor.execute(sql)

connection.commit()

cursor.execute("select * from customers where city = 'Oslo'")
result = cursor.fetchall()

for i in result :
    print(i[1])

connection.close()
print("veritabanı bağlantısı hazır.")

