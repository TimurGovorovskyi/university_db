import sqlite3

# Підключення до бази даних
db = sqlite3.connect("university.db")
cursor = db.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        major TEXT
        )'''
)

cursor.execute('''
    CREATE TABLE IF NOT EXISTS courses(
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT,
        instructor TEXT
        )'''
)

cursor.execute('''
    CREATE TABLE IF NOT EXISTS students_courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        FOREIGN KEY (student_id) REFERENCES students (id)
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
    )'''
)


while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. 3aреєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        name = input("Введіть ім'я студента: ")
        age = int(input("Введіть вік стунента: "))
        major = input("Введіть спеціальність студента: ")
        cursor.execute('''INSERT INTO students (name, age, major) VALUES (?, ?, ?)''', (name, age, major))
        db.commit()

    elif choice == "2":
        course_name = input("Введіть назву курсу: ")
        instructor = input("Введіть ім'я вчителя: ")
        cursor.execute('''INSERT INTO courses (course_name, instructor) VALUES (?, ?)''', (course_name, instructor))
        db.commit()

    elif choice == "3":
        students = cursor.execute('''SELECT * FROM students''').fetchall() # [(1, "Bob", 19, "Math"), (2, "Bob", 19, "Math")]
        print("Список студентів")
        for student in students:
            print(student)
        
    elif choice == "4":
        courses = cursor.execute('''SELECT * FROM courses''').fetchall()
        for course in courses:
            print(courses)

    elif choice == "5":
        student_id = int(input("Введіть ID студента: "))
        course_id = int(input("Введіть ID курса: "))

        student_id_exist = cursor.execute('''SELECT id FROM students WHERE  id = ?''', (student_id,)).fetchone()
        course_id_exist = cursor.execute('''SELECT course_id FROM courses WHERE  course_id = ?''', (course_id,)).fetchone()

        if not student_id_exist:
            print(f"Студента з ID {student_id} не існує в базі даних.")
        elif not course_id_exist:
            print(f"Курса з ID {course_id} не існує в базі даних.")
        else:
            cursor.execute('''INSERT INTO students_courses (student_id, course_id) VALUES (?, ?)''', (student_id, course_id))
            db.commit()
            print(f"Студента з ID {student_id} додано на курс з ID {course_id}.")

    elif choice == "6":
        course_id = int(input("Введіть ID курса: "))
        students_on_course = cursor.execute('''
                                            SELECT students.id, students.name
                                            FROM students
                                            JOIN students_courses
                                            ON students.id = students_courses.student_id
                                            WHERE students_courses.course_id = ?
                                            ''', (course_id,)).fetchall()
        print(f"Список студентів на курсі з ID {course_id}: ")
        for student in students_on_course:
            print(student)
            
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")