class Student:
    # 클래스 변수: 모든 인스턴스가 공유
    school_name = "Python University"

    def __init__(self, name):
        # 인스턴스 변수: 각 인스턴스마다 독립적
        self.name = name

# 인스턴스 생성
student1 = Student("James")
student2 = Student("Maria")

# 인스턴스 변수 출력
print(f"학생 1의 이름: {student1.name}") # 출력: 학생 1의 이름: James
print(f"학생 2의 이름: {student2.name}") # 출력: 학생 2의 이름: Maria

print("--------------------")

# 클래스 변수 출력
print(f"학생 1의 학교: {student1.school_name}") # 출력: 학생 1의 학교: Python University
print(f"학생 2의 학교: {student2.school_name}") # 출력: 학생 2의 학교: Python University

print("--------------------")

# 클래스 변수 수정
Student.school_name = "New Python University"

# 수정 후 다시 출력하면 모든 인스턴스에 반영됨
print(f"학생 1의 학교 (수정 후): {student1.school_name}") # 출력: 학생 1의 학교 (수정 후): New Python University
print(f"학생 2의 학교 (수정 후): {student2.school_name}\n") # 출력: 학생 2의 학교 (수정 후): New Python University


my_dict = {'a': 1, 'b': 2}
a = 'asd\'\''
print(a)
print(my_dict.items()) # dict_items([('a', 1), ('b', 2)])