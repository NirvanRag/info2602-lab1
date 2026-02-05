from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref:
                filtered_students.append(student)
        return filtered_students
    return data

@app.get('/stats')
async def stats():
    pref_count = {}
    programme_count = {}

    for student in data:
        pref = student.get('pref')
        programme = student.get('programme')
        pref_count[pref] = pref_count.get(pref, 0) + 1
        programme_count[programme] = programme_count.get(programme, 0) + 1

    return {
        "Chicken": pref_count.get("Chicken", 0),
        "Computer Science (Major)": programme_count.get("Computer Science (Major)", 0),
        "Computer Science (Special)": programme_count.get("Computer Science (Special)", 0),
        "Fish": pref_count.get("Fish", 0),
        "Information Technology (Major)": programme_count.get("Information Technology (Major)", 0),
        "Information Technology (Special)": programme_count.get("Information Technology (Special)", 0),
        "Vegetable": pref_count.get("Vegetable", 0)
    }

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return a + b

@app.get("/subtract/{a}/{b}")
def subtract(a: int, b: int):
    return a - b

@app.get("/multiply/{a}/{b}")
def multiply(a: int, b: int):
    return a * b

@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    return a / b
