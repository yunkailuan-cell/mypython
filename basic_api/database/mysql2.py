import pymysql
import json
connection = pymysql.connect(host='localhost',
                             user='root',
                             password='123456',
                             database='student',
                             charset='utf8',
                             cursorclass=pymysql.cursors.DictCursor)
cursor = connection.cursor()
cursor.execute('select * from student limit 15')
rows = cursor.fetchall()
for row in rows:
    print(json.dumps(row,ensure_ascii=False))
cursor.close()
connection.close()
