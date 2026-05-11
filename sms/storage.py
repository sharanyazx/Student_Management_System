
# converting python objects to json strings
import json           

# importing student class from models.py 
# why . ?  Because models.py is inside the sms folder and student class is inside models.py
# student class is imported from models.py

from sms.models import Student  

'''  Mainly storage function is for 2 reason ]
 this both are functions
1. loading student data from json file 
2. saving student data to json file 

'''

#  1.  save_data function
def save_data(students):
    data = []        # saving student data in list
    for s in students:
        data.append({
            "name": s.name,
            "age": s.age,
            "marks": s.marks
        })
    
    # converting list of dict to json string
    # this function is only for saving student data to json file 
    with open("students.json", "w") as f:
        json.dump(data, f)

#  2.  load_data function
def load_data():
    students = []      #  loading student data from json file
    try:
        with open("students.json", "r") as f:
            data = json.load(f)
# iterating over list of dicts
            for d in data:
                students.append(Student(d["name"], d["age"], d["marks"]))  # creating objects
 
    except FileNotFoundError:
        pass

    return students