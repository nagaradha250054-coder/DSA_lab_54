class student:
    def __init__(self,rollno,name,course):
        self.rollno=rollno
        self.name=name
        self.course=course
    def display(self):   
        print("my roll number is"+str(self.rollno))
        print("my name is"+str(self.name))
        print("my course is"+str(self.course))

s1=student(101,"Jhon","AI&DS")
s1.display()
s2=student(102,"Raj","CSBS")
s2.display()
        
