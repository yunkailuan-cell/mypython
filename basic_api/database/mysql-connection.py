import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="123456",
    database="test"
)
cursor = db.cursor(dictionary=True)
cursor.execute("select * from game_player_battle_detail")
rows = cursor.fetchall()
for row in rows:
    print(row)
cursor.close()
db.close()

