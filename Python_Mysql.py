import mysql.connector

def get_connection():
    try:
        connection = mysql.connector.connect(
                        host="127.0.0.1",
                        port = "3306",
                        user="root",
                        passwd="Pubg@12345",
                        database="student")
        return connection
    except mysql.connector.Error as error:
        print("database conn failed:", error)
        return None

def create_table():
    connection = get_connection()
    if connection is None:
        return
    cursor = None
    try:
        cursor = connection.cursor()
        sql = """
        CREATE TABLE IF NOT EXISTS students (
                student_id INT PRIMARY KEY AUTO_INCREMENT,
                student_name VARCHAR(100) NOT NULL,
                student_email VARCHAR(100) UNIQUE NOT NULL,
                student_course VARCHAR(100) NOT NULL,
                student_fee DECIMAL(10, 2) NOT NULL
            )
        """
        cursor.execute(sql)
        connection.commit()
    except Exception as error:
        print("Error while creating table,", error)
create_table()
def add_student():
    connection = get_connection()
    cursor = connection.cursor()

    student_name = input("Enter student name: ").strip()
    student_email = input("Enter student email: ").strip()
    student_course = input("Enter student course: ").strip()
    student_fee = float(input("Enter student fee: "))

    sql = """
          INSERT INTO students
              (student_name, student_email, student_course, student_fee)
          VALUES (%s, %s, %s, %s) \
          """

    values  = (
        student_name,
        student_email,
        student_course,
        student_fee
    )

    cursor.execute(sql, values)
    connection.commit()
    print("Student Inserted....")
    connection.close()
add_student()

def view_all_students():
    connection = get_connection()
    cursor = connection.cursor()

    sql = "select * from students"

    cursor.execute(sql)

    students = cursor.fetchall()
    for student in students:
        print(student)
print("-------------------------------")
view_all_students()