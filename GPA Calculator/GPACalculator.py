#GPACalculator.py

"""This program wil ask for the courses a student took and their grades in each class then caululate their GPA"""

class Course:
    """This class will take course names, number of credits, and grade"""
    
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
        
    def __repr__(self):
        return f"{self.name.upper()}, {self.grade.upper()}, {self.credit} credits"
    
    def getPoints(grade, credit):
        """This method caluculates and returns points earned for the course"""
        if grade == "A":
            return 4 * credit
        
        if grade == "B":
            return 3 * credit
        
        if grade == "C":
            return 2 * credit
            
        if grade == "D":
            return 1 * credit
            
        if grade == "F":
            return 0 * credit
        
    @property #property for credit
    def credit(self): #getter
        return self._credit
    
    @credit.setter 
    def credit(self, credit): #setter
        if credit < 0:
            raise ValueError("Credits must be positive integer")
        self._credit = credit
        
        
    @property #property for grade
    def grade(self): #getter
         return self._grade
     
    @grade.setter 
    def grade(self, grade): #setter
         if grade not in ("A", "B", "C", "D", "F"):
             raise ValueError("Grade must be A, B, C, D, F")
         self._grade = grade
         
         
         
         
         
         
total_credits = 0
total_points = 0
grades = []
credit_list = []

courses = int(input("How many courses did you take?"))

if courses < 0:
    raise ValueError("Number of courses must be positive")
    
for i in range(courses):
    classes = input(f"what is the name of course{i + 1}:")
    letter = input("What letter grade did you get?").upper()
    creds = int(input(f"How many credits is course {i + 1}:"))
    
    credit_list += [creds]
    course_info = Course(classes, creds, letter)
    print(course_info)
    grades.append(letter)
    total_credits += creds
    
grades.sort()

print("Your grades in order are:")
for x in range(courses):
    exp = grades[x]
    print(exp)
    total_points += Course.getPoints(exp, credit_list[x])
    
print(f"Your GPA is {total_points / total_credits: .3f}")
    
    
    
    
    
    
    
    
