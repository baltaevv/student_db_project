from db.database import Database
from db.queries import *

def main():
    db = Database()
    
    if not db.connect():
        return
    
    db.create_tables()
    
    while True:
        print("\n" + "=" * 40)
        print(" Студенческая база данных")
        print("=" * 40)
        print("1. Добавить студента")
        print("2. Показать всех студентов")
        print("3. Найти студента")
        print("4. Выход")
        
        choice = input("\nВыберите действие (1-4): ")
        
        if choice == '1':
            name = input("Имя: ")
            last = input("Фамилия: ")
            age = int(input("Возраст: "))
            email = input("Email: ")
            course = input("Курс: ")
            grade = float(input("Оценка: "))
            
            db.execute_query(INSERT_STUDENT, (name, last, age, email, course, grade))
            print(" Студент добавлен!")
        
        elif choice == '2':
            students = db.fetch_all(SELECT_ALL_STUDENTS)
            print("\n" + "-" * 50)
            for s in students:
                print(f"{s['id']}. {s['first_name']} {s['last_name']} - {s['course']} ({s['grade']})")
            print("-" * 50)
        
        elif choice == '3':
            term = input("Введите имя или фамилию: ")
            results = db.fetch_all(SEARCH_STUDENTS, (f"%{term}%", f"%{term}%"))
            for s in results:
                print(f"• {s['first_name']} {s['last_name']} - {s['course']}")
        
        elif choice == '4':
            print("До свидания!")
            break
        
        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()