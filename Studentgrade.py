class Student:
    def __init__(self, name):
        self.__name = name
        self.__grades = {} 

    def add_grade(self, subject, score):
        if 0 <= score <= 100:
            self.__grades[subject] = score
            print(f"Grade added: {subject} = {score}")
        else:
            print("Error: Score must be between 0 and 100.")

    def calculate_average(self):
        if self.__grades == {}:
            return 0
        total = sum(self.__grades.values())
        avg = total / len(self.__grades)
        return avg

    def get_info(self):
        average = self.calculate_average()
        print(f"Student Name: {self.__name}")
        print(f"Average Grade: {average:.2f}")

    def grades(self):
        return self.__grades.copy()  


student1 = Student("John Doe")
student1.add_grade("Math", 95)
student1.add_grade("Science", 88)
student1.add_grade("History", 102)

student1.get_info()
