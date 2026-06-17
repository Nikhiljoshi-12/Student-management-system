import json
from abc import ABC,abstractmethod
from pathlib import Path

database = "school_data.json"   #original database
data={"students" : [] , "teachers" : []}  #copied database

if Path(database).exists():
    with open(database,"r") as f:
        content=f.read()
        if content:
            data=json.loads(content)

def save():
    with open(database,"w") as f:
        json.dump(data,f,indent=4)           


class person(ABC):
    
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass
  
    @abstractmethod
    def show_details(self):
        pass

    @staticmethod 
# is method ka use email ko validate krne k lie h ki email shi enter
#  kri h ya nhi...yah hmare student aur teacher dono m help krega
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        else:
            return False

class student(person):
    def get_roles(self):
        return "student"
    def register(self):
        name=input("enter your name :-")
        age=int(input("enter your age :-"))
        email=input("enter your email :-") 
        Roll_no=int(input("enter your roll no"))

        if not person.validate_email(email):
            print("Invalid email")
            return
        
        for  i in data["students"]:
            if i['Roll_no']==Roll_no:
                print("Roll no already exists ! ")
                return
            
        data['students'].append({
                "name" : name,
                "age" : age,
                "Email" : email,
                "Roll_no" : Roll_no,   
                "grades" : {}
            })   
        
        save()
        print(f"student {name} Registered")
        
    def show_details(self):
        Roll_no=int(input("enter your roll no :-"))
        for s in data['students']:
            if s['Roll_no']==Roll_no:
                grades=s['grades']
                avg=sum(grades.values())/len(grades) if grades else 0

                print(f"\n name  : {s['name']}")
                print(f" Roll no : {s['Roll_no']}")
                print(f"grades : {grades}")
                print(f" average : {avg:.1f}")  
                return
                



    def add_grades(self):
        Roll_no=int(input("tell your roll no:-"))
        subject=input("Subject :-")
        marks=float(input("marks : "))

        for i in data['students']:
            if i['Roll_no']==Roll_no:
                 i['grades'][subject]=marks
                 save()
                 print("grades added successfully")
                 return
        print("stduent not found!!")
                 

class teacher(person):

    def get_roles(self):
        return "teacher"

    def register(self):
        name=input("enter your name :-")
        age=int(input("enter your age :-"))
        email=input("enter your email :-") 
        subject=input("enter your subject :-")
        emp_id=int(input("enter your emp id :-"))

        if not person.validate_email(email):
            print("Invalid email")
            return

        for i in data["teachers"]:
            if i['emp_id']==emp_id:
                print("teacher already exists ! ")
                return

        data['teachers'].append({
            "name" : name,
            "age" : age,
            "Email" : email,
            "subject": subject,
            "emp_id" : emp_id,
        })

        save()
        print(f"teacher {name} Registered")

    def show_details(self):
        emp_id=int(input("enter your emp id :-"))
        for t in data['teachers']:
            if t['emp_id']==emp_id:
        
                print(f"\n name  : {t['name']}")
                print(f" Subject : {t['subject']}")
                print(f"emp_id : {t['emp_id']}")
                return
        print("teacher not found !!")       


stud=student()
tech=teacher()


print("Press 1 to register a student")
print("Press 2 to register a teacher")
print("Press 3 to add grades")
print("Press 4 to show a student details")
print("Press 5 to show a teacher details")

choice = int(input("Please tell your choice :-"))

if choice==1:
    stud.register()
elif choice==2:
    tech.register()    
elif choice==3:
    stud.add_grades()  
elif choice==4:
    stud.show_details()
elif choice==5:
    tech.show_details()  