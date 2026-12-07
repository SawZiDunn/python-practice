from fastapi import FastAPI, Request, Query, Body, Form, Depends
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from models import Student, Subject, CreateStudent, CreateSubject, EnrollSubject

app = FastAPI()

db = {
    "students":  [
        {"id": 0, "name": "saw", "age": 20, "enrolledSubjects": list()}
    ],
    "subjects": [
        {"id": 11, "title": "dsa"},
        {"id": 12, "title": "python"},
    ]
}


@app.get("/students")
def getAllStudents():
    if "students" not in db or len(db["students"]) == 0:
        return {"msg": "No Students in db"}
    
    return {"students": db["students"]}


@app.post("/students")
def createNewStudent(student: CreateStudent):

    if "students" not in db:
        db["students"] = list()

    new_student = {
        "id": len(db["students"]), 
        **student.model_dump() # need to convert pydantic obj instance to json and then use spread operator
        # enrolled subjects is empty list by default
    }

    db["students"].append(new_student)
    return {"msg": "new student created", "student": db["students"][len(db["students"]) - 1]}

@app.get("/subjects")
def getAllSubjects():
    if "subjects" not in db or len(db["subjects"]) == 0:
        return {"msg": "No subjects in db"}
    
    return {"subjects": db["subjects"]}


@app.post("/subjects")
async def addNewSubject(subject: CreateSubject):
    if "subjects" not in db:
        db["subjects"] = list()
    
    db["subjects"].append(subject.model_dump())

    return {"msg": "subject added", "subject": subject.model_dump()}


@app.post("/enroll")
async def enrollSubject(body: EnrollSubject):

    # body = body.model_dump()
    # student_id = body["student_id"] # don't do this, not necessary
    student_id = body.student_id
    subject_id = body.subject_id

    students = db["students"]
    student = None
    for i in students:
        if i["id"] == student_id:
            student = i
    
    if not student:
        return {"msg": "student not found"}

    subject = None
    subjects: list[Subject] = db["subjects"]
    for i in subjects:
        if i["id"] == subject_id:
            subject = i
    if not subject:
        return {"msg": "subject not found"}
    
    student["enrolledSubjects"].append(subject)
    return {"msg": "new course enrolled"}










    









        
