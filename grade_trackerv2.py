import json


class Students:
    def __init__(self,name):
        self.name=name
        self.grades=[]

    def add_grade(self, grade):

        if isinstance(grade, list):
            self.grades.extend(grade)
        else:
            self.grades.append(grade)

    def calculate_average(self):
        return sum(self.grades)/len(self.grades)
    
    def get_letter_grade(self):
        avg= self.calculate_average()

        if avg >=90:
            return "A+"
        elif avg >=80:
            return "A"
        elif avg >=70:
            return "B+"
        elif avg >=60:
            return "B"
        else:
            return "NG"
        

    def to_dict(self):
        return {
            "name": self.name,
            "grades": self.grades
        }
        
    @staticmethod
    def from_dict(data):
        s= Students(data['name'])
        s.grades= data['grades']
        return s


        
students= [
    Students("max"),
    Students("lewis"),
    Students("oscar"),
    Students("lando")

]

def save_data():
    data= [s.to_dict() for s in students]
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    with open("data.json", "r") as f:
        raw_data=json.load(f)

        students.clear()
        for item in raw_data:
         students.append(students.from_dict(item))



def view_all():
    for index,student in enumerate(students):
        print(f"{index}: {student.name}")


def main():
    load_data()
    while True:  
        print("\n*Menu*")
        print("1. Add new student")
        print("2. Add grade to student")
        print("3. View all students")
        print("4. View specific student's report")
        print("5. Quit")

        try:
            choice= int(input("Enter choice you want to perform: "))
        except ValueError:
            print("invalid input, enter between 1 and 5!")
            continue

        if choice==1:
            new_input= input("Enter name of new Student: ")
            new_student= Students(new_input)
            students.append(new_student)
            print(f"{new_input} sucessfully added")
            save_data()

        elif choice==2:
            view_all()
            try:
                chc= int(input("Enter student index to add grade to: "))
                student=students[chc]
            except ValueError:
                print("invalid input!!")
                continue

            grade_input= input("Enter grades for this student: ")

            if ',' in grade_input:
                grade= [ int(p.strip()) for p in grade_input.split(',')]
                student.add_grade(grade)
                print(f"grades sucessfully added for {student.name}")

            else:
                student.add_grade(grade_input)
                print(f"grade sucessfully added for {student.name}")
            save_data()

        elif choice==3:
            view_all()

        elif choice==4:
            view_all()
            try:
                idx= int(input("Enter student index to see full grade: "))
                student=students[idx]
            except ValueError:
                print("invalid value! enter valid one")
                continue

            print(f"Grade of {student.name}:")
            print(f"Grades: {student.grades}")
            print(f"Average: {student.calculate_average()}")
            print(f"Letter grade: {student.get_letter_grade()}")

    
main()
                
                


        


        





        