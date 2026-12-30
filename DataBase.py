import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()
cursor.execute(
    '''CREATE TABLE student(
       id Integer Primary key,
       name text
       )
       '''
)
conn.commit()
conn.close()