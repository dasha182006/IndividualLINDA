import sqlite3

#устанавливаем соединение с БД
connection = sqlite3.connect("my_database.db")
cursor = connection.cursor()
"""
#Создаем таблицу Users
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users(
id INTEGER PRIMARY KEY,
username TEXT NOT NULL,
email TEXT NOT NULL,
age INTEGER
)
''')


# вставка
cursor.execute("INSERT INTO Users (username, email, age) VALUES (?, ?, ?)",("newuser", "newuser@example.com",28))
#изменениен
#cursor.execute("UPDATE Users SET age = ? WHERE username = ?", (29, "newuser") )
#удаление
#cursor.execute("DELETE FROM Users WHERE username = ?", ("newuser" ,))
cursor.execute("SELECT * FROM Users")
users=cursor.fetchall()

for user in users:
    print(user)

#выбираем имя и возрост пользователя страше 25 лет
cursor.execute("SELECT username ,age FROM Users WHERE age> ?", (25,))
results = cursor.fetchall()

for row in results:
    print(row)

#получаем средний возрост пользователей для каждого возроста
   
cursor.execute("SELECT age , AVG (age) FROM Users GROUP BY age")
results = cursor.fetchall()

for row in results:
    print(row)

#фильтр группы по среднему возросту больше 30
cursor.execute("SELECT age , AVG (age) FROM Users GROUP BY age HAVING AVG(age) > ?", (30,))
filtered_results = cursor.fetchall()

for row in filtered_results:
    print(row)

#Выбираем и сортируем пользователей по возросту по убыванию
cursor.execute("SELECT username ,age FROM Users ORDER BY age  DESC")
results = cursor.fetchall()



cursor.execute('''
SELECT username, age, AVG(age)
FROM Users
GROUP BY age
HAVING AVG(age)> ?
ORDER BY age DESC
''', (30,))
results = cursor.fetchall()

for row in results:
    print(row)


for row in results:
    print(row)

#использвание агрегатных функций: Count sum avg min max
#COUNT
cursor.execute("SELECT COUNT(*) FROM Users")
total_users = cursor.fetchone()[0]
print("общее количество пользователей: ", total_users)
#SUM
cursor.execute("SELECT SUM(age) FROM Users")
total_age = cursor.fetchone()[0]
print("общаяя сумма возростов пользователей:", total_age)
#AVG
cursor.execute("SELECT AVG(age) FROM Users")
average_age = cursor.fetchone()[0]
print("средний возрост пользователей:", average_age)
#min
cursor.execute("SELECT MIN(age) FROM Users")
min_age = cursor.fetchone()[0]
print("Минимальный возрост среди пользователей:", min_age)
#max
cursor.execute("SELECT MAX(age) FROM Users")
max_age = cursor.fetchone()[0]
print("Максимальный возрост среди пользователей:", max_age)
#находим пользователей с ниаиболшим возростом
cursor.execute('''
SELECT username, age
FROM Users
WHERE age = (SELECT MAX(age) FROM Users)
''')
oldest_users = cursor.fetchall()

for users in oldest_users:
    print(users)

#выбираем всех пользователей
cursor.execute("SELECT * FROM Users")
users=cursor.fetchone()
for user in users:
    print(user)


#выбираем первого пользователя
cursor.execute("SELECT * FROM Users")
first_user = cursor.fetchone()
print(first_user)

#выбираем первых 5 пользователей
cursor.execute("SELECT * FROM Users")
first_five_users = cursor.fetchmany(5)
print(first_five_users)

#выбираем всех пользователей
cursor.execute("SELECT * FROM Users")
all_users = cursor.fetchall()
print(all_users)

#все 
cursor.execute("SELECT * FROM Users")
users = cursor.fetchall()
for user in users:
    print(user)

cursor.execute("SELECT * FROM Users")
users = cursor.fetchall()
#преабразуем результат в список словорей
users_list=[]
for user in users:
    user_dict={
        "id": user[0],
        "username":user[1],
        "email":user[2],
        "age": user[3]
    }
users_list.append(user_dict)

for user in users_list:
    print(user)


#выбирем пользователя с неизвестным возростом
cursor.execute("SELECT * FROM Users WHERE age IS NULL")
unknow_age_users=cursor.fetchall()

for user in unknow_age_users:
    print(user)

#операторы BEGIN COMMIT POLLBACK
try:
    cursor.execute("INSERT INTO Users (username, email) VALUES (?, ?)", ("user1", "user1@example.com"))
    cursor.execute("INSERT INTO Users (username, email) VALUES (?, ?)", ("user2", "user2@example.com"))

    cursor.execute("COMMIT")
except:
    cursor.execute("ROLLBACK")

with sqlite3.connect("my_database.db") as connection:
    cursor=connection.cursor()

    try:
        with connection:
            cursor.execute("INSERT INTO Users(username, email) VALUES (?, ?)", ("user3", "user3@example.com"))
            cursor.execute("INSERT INTO Users(username, email) VALUES (?, ?)", ("user4", "user4@example.com"))
    except:
        #ошибки будут приводить к автоматическому отказу транзации
        pass


#prepared
query = "SELECT *FROM Users WHERE AGE > ?"
cursor.execute(query, (25,))
users =cursor.fetchall()

for user in users:
    print(user)



#views
cursor.execute("DROP VIEW IF EXISTS ActiveUsers")
cursor.execute("CREATE VIEW ActiveUsers AS SELECT * FROM Users WHERE id =1")
cursor.execute("SELECT * FROM ActiveUsers")
active_users = cursor.fetchall()

for user in active_users:
    print(user)

cursor.execute('''
CREATE TABLE IF NOT EXISTS Users(
id INTEGER PRIMARY KEY,
username TEXT NOT NULL,
email TEXT NOT NULL,
age INTEGER,
create_at TIMESTAMP DEFAULT CURRENT_TIMESTAP
)
''')

cursor.execute('''
CREATE TRIGGER IF NOT EXISTS update_created_at
AFTER INSERT ON Users
BEGIN
UPDATE Users SET created_at = CURRENT_TIMESTAMP WHERE
id = NEW.id;
END
''')


cursor.execute('CREATE INDEX idx_username ON Users(username)')
"""
cursor.execute('''
CREATE TABLE IF NOT EXISTS Tasks(
id INTEGER PRIMARY KEY,
title TEXT NPT NULL,
status TEXT DEFAULT 'Not Started'
)
''')

#функция для добавления новой задачи
def add_task(title):
    cursor.execute('INSERT INTO Tasks (title) VALUES (?)', (title,))
    connection.commit()
#функция для обнавления статуса задачи
def update_task_status(task_id, status):
    cursor.execute('UPDATE Tasks SET status = ? WHERE id = ?', (status, task_id))
    connection.commit()
#функция для вывода списка задач
def list_tasks():
    cursor.execute('SELECT * FROM Tasks')
    tasks = cursor.fetchall()
    for task in tasks:
        print(task)

add_task('Подготовить презентацию')
add_task('Закончить отчет')
add_task('Подготовить ужин')

update_task_status(2,'In Progress')
list_tasks()                   



connection.commit()
connection.close()
