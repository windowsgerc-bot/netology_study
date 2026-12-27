class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_course(self, course_name):
        self.courses_in_progress.append(course_name)

    def add_finished_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course_name, grade):
        if not isinstance(grade, (int, float)) or not (0 <= grade <= 10):
            return 'Ошибка'
        if isinstance(lecturer, Lecturer) and course_name in self.courses_in_progress and course_name in lecturer.courses_attached:
            if course_name in lecturer.grades:
                lecturer.grades[course_name] += [grade]
            else:
                lecturer.grades[course_name] = [grade]
            return
        else:
            return 'Ошибка'

    def average_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self) -> str:
        return (f'Имя: {self.name}\nФамилия: {self.surname}'
                f'\nСредняя оценка за домашние задания: {self.average_grade():.1f}'
                f'\nКурсы в процессе изучения: {", ".join(self.courses_in_progress)}'
                f'\nЗавершенные курсы: {", ".join(self.finished_courses)}'
                )

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average_grade() >= other.average_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self) -> str:
        return (f'Имя: {self.name}\nФамилия: {self.surname}'
                f'\nСредняя оценка за лекции: {self.average_grade():.1f}')

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() >= other.average_grade()
        return NotImplemented


class Reviewer(Mentor):
    def rate_hw(self, student, course_name, grade):
        if isinstance(student,
                      Student) and course_name in self.courses_attached and course_name in student.courses_in_progress:
            if course_name in student.grades:
                student.grades[course_name] += [grade]
            else:
                student.grades[course_name] = [grade]
            return True
        else:
            return 'Ошибка'


def average_lecture_for_course(lecturers, course_name):
    """Средняя оценка за лекции по всем лекторам в рамках курса."""
    all_grades = []
    for lecturer in lecturers:
        all_grades.extend(lecturer.grades.get(course_name, []))
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

def average_hw_for_course(students, course_name):
    """Средняя оценка за ДЗ по всем студентам в рамках конкретного курса."""
    all_grades = []
    for student in students:
        all_grades.extend(student.grades.get(course_name, []))
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # True
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

# --- лекторы ---
lec1 = Lecturer('Иван', 'Иванов')
lec2 = Lecturer('Пётр', 'Петров')
lec1.courses_attached += ['Python']
lec2.courses_attached += ['Python']

st1 = Student('Анна', 'Смирнова', 'Ж')
st2 = Student('Борис', 'Кузнецов', 'М')
st1.courses_in_progress += ['Python']
st2.courses_in_progress += ['Python']

st1.rate_lecture(lec1, 'Python', 10)
st2.rate_lecture(lec1, 'Python', 8)
st2.rate_lecture(lec2, 'Python', 9)

print(lec1 < lec2)   # False (9.0 vs 9.0? посчитай сам) — должно работать без TypeError
print(lec1 > lec2)
print(lec1 == lec2)

# --- студенты ---
rev = Reviewer('Пётр', 'Петров')
rev.courses_attached += ['Python']

rev.rate_hw(st1, 'Python', 9)
rev.rate_hw(st1, 'Python', 10)
rev.rate_hw(st2, 'Python', 7)

print(st1 > st2)     # True
print(st1 == st2)    # False
print(str(st1))
print(str(lec1))
print(str(rev))

# 2 экземпляра каждого класса
students = [Student('Анна', 'Смирнова', 'Ж'), Student('Борис', 'Кузнецов', 'М')]
lecturers = [Lecturer('Иван', 'Иванов'), Lecturer('Пётр', 'Петров')]
reviewers = [Reviewer('Ольга', 'Орлова'), Reviewer('Сидор', 'Сидоров')]

# курсы
for s in students:
    s.courses_in_progress += ['Python', 'Java']
for l in lecturers:
    l.courses_attached += ['Python', 'Java']
for r in reviewers:
    r.courses_attached += ['Python', 'Java']

# оценки
reviewers[0].rate_hw(students[0], 'Python', 9)
reviewers[0].rate_hw(students[0], 'Python', 10)
reviewers[1].rate_hw(students[1], 'Python', 7)
reviewers[1].rate_hw(students[1], 'Java', 8)

students[0].rate_lecture(lecturers[0], 'Python', 10)
students[1].rate_lecture(lecturers[0], 'Python', 8)
students[1].rate_lecture(lecturers[1], 'Python', 9)
students[0].rate_lecture(lecturers[1], 'Java', 7)

# вызовы всех методов
print(students[0], students[1])
print(lecturers[0], lecturers[1])
print(reviewers[0], reviewers[1])
print(students[0] == students[1], students[0] < students[1])
print(lecturers[0] == lecturers[1], lecturers[0] < lecturers[1])

print(average_hw_for_course(students, 'Python'))
print(average_lecture_for_course(lecturers, 'Python'))
print(average_hw_for_course(students, 'Java'))
print(average_lecture_for_course(lecturers, 'Java'))