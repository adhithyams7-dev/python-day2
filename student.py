class Student:
    def __init__(self,name,rollno,sub):
        self.name=name
        self.rollno=rollno
        self.sub=sub
    def show(self):
        print("Name:",self.name)
        print("Roll Number:",self.rollno)
        print("Subject:",self.sub)
s=Student("Adhithya",10,"maths")
s.show()
