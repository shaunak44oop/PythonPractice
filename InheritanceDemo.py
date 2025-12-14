class Employee:
    def __init__(self, name, emp_id): #This is a constructor
        self.name=name
        self.emp_id=emp_id # These are instance variables
    def __str__(self):
        return f"{self.name} {self.emp_id} "  #f stands formatted output this prints all properties of object {to sring concept]
    def working(self):
        return f"{self.name} is working"
    def eating(self):
        return "The employee is eating"
class Manager(Employee):
    def __init__(self, name, emp_id, dep_name):
        super().__init__(name, emp_id) #refers to employee class
        self.dep_name=dep_name
    def __str__(self):
        return f"{self.name} {self.emp_id} {self.dep_name}" # override
class SeniorManager(Manager):
    def __init__(self, name, emp_id, dep_name, subject):
        super().__init__(name, emp_id, dep_name)
        self.subject=subject #Multilevel inheritance
class Student:
    def __init__(self,name, roll_no):
        self.name=name
        self.roll_no=roll_no
    def __str__(self):
        return f"{self.name} {self.roll_no}" #tostring method
    def studying(self):
        return f"{self.name} is studying"
    def eating(self):
        return "The student is eating"

class WorkingStudent(Employee, Student): #Method resolution order
    def __init__(self, name, emp_id, roll_no):
        Employee.__init__(self, name, emp_id) # Segregating values to each class.
        Student.__init__(self, name, roll_no)





if __name__=="__main__":
    emp1=Employee("Shaunak", 61235) #creating object
    print(emp1)

    emp2=Manager("Koushik", 12863, "Marketing") #child object
    print(emp2)

    emp3=SeniorManager("John", 87123, "Operations", "Financial Security")

    student1=Student("Ananya", 1062)
    print(student1)

    workingstudent1= WorkingStudent("Jane", 76352, 1063)
    print(workingstudent1.eating())
    print(workingstudent1.emp_id, workingstudent1.roll_no)

