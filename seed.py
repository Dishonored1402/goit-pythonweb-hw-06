import random
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Student, Group, Teacher, Subject, Grade

engine = create_engine('postgresql://postgres:mysecretpassword@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()
fake = Faker()

def seed_data():
    groups = [Group(name=f"Група {i}") for i in ["A", "B", "C"]]
    session.add_all(groups)
    
    teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    
    subject_names = ["Математика", "Фізика", "Програмування", "Історія", "Англійська", "Хімія", "Дизайн", "Біологія"]
    subjects = []
    for s_name in subject_names:
        subjects.append(Subject(name=s_name, teacher=random.choice(teachers)))
    session.add_all(subjects)
    
    for _ in range(40):
        student = Student(fullname=fake.name(), group=random.choice(groups))
        session.add(student)
        
        for _ in range(20):
            grade = Grade(
                student=student,
                subject=random.choice(subjects),
                grade=random.randint(2, 5),
                grade_date=fake.date_this_year()
            )
            session.add(grade)
    
    session.commit()
    print("Базу даних успішно заповнено!")

if __name__ == "__main__":
    seed_data()