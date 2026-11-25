student={
    1: {"name": "shreyash", "marks": 85},
    2: {"name": "ananya", "marks": 90},
    3: {"name": "rahul", "marks": 78}
}

for roll,details in student.items():
    print(f"Roll Number: {roll}, Name: {details['name']}, Marks: {details['marks']}")
