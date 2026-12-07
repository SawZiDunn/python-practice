from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import bcrypt
import transaction
import BTrees.OOBTree
import ZODB, ZODB.FileStorage
from random import randint
from contextlib import asynccontextmanager
from models import Student, Course, Token, Enrollment
from schema import *


@asynccontextmanager
async def lifespan(app: FastAPI):
    global db, root
    storage = ZODB.FileStorage.FileStorage("mydata.fs")
    db = ZODB.DB(storage)
    connection = db.open()
    root = connection.root()

    if not hasattr(root, "students"):
        root.students = BTrees.OOBTree.BTree()
    if not hasattr(root, "courses"):
        root.courses = BTrees.OOBTree.BTree()
    if not hasattr(root, "tokens"):
        root.tokens = BTrees.OOBTree.BTree()

    if len(root.courses) == 0:
        c1 = Course(101, "Computer Programming", 4)
        c1.setGradeSchema([
            {"Grade": "A", "min": 90, "max": 100},
            {"Grade": "B", "min": 80, "max": 89},
            {"Grade": "C", "min": 70, "max": 79},
            {"Grade": "D", "min": 60, "max": 69},
            {"Grade": "F", "min": 0, "max": 59},
        ])
        c2 = Course(201, "Web Programming", 4)
        c2.setGradeSchema(c1._gradeSchema)
        c3 = Course(202, "Software Engineering", 5)
        c3.setGradeSchema(c1._gradeSchema)
        root.courses[101] = c1
        root.courses[201] = c2
        root.courses[202] = c3
        transaction.commit()

    # seed one test student
    if 1101 not in root.students:
        s = Student(1101, "student 1", hash_password("123"))
        e1 = s.enrollCourse(root.courses[101], 75)
        e2 = s.enrollCourse(root.courses[201], 81)
        e3 = s.enrollCourse(root.courses[202], 57)
        root.students[1101] = s
        transaction.commit()

    app.state.connection = connection
    yield

    connection = getattr(app.state, "connection", None)
    if connection:
        connection.close()
    db.close()


app = FastAPI(lifespan=lifespan)

def hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

def verify_password(plain: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed)

def gen_token(student_id: int) -> str:
    for token, s_id in root.tokens.items():
        if s_id == student_id:
            return token
    token = "%020x" % randint(0, 0xFFFFFFFFFFFFFFFFFFFF)
    while token in root.tokens:
        token = "%020x" % randint(0, 0xFFFFFFFFFFFFFFFFFFFF)
    root.tokens[token] = student_id
    transaction.commit()
    return token

def verify_token(token: str):
    token = token.lower().strip()
    return root.tokens.get(token, None)

async def get_current_student(authorization: str = Header(...)) -> Student:
    if not authorization.startswith("token "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization[len("token "):].strip().lower()
    sid = verify_token(token)

    if not sid or int(sid) not in root.students:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return root.students[sid]

@app.get("/")
async def root_index():
    return {"msg": "ZODB FastAPI Student System running."}

@app.get("/student/all")
async def getAllStudents():
    data = list()
    for cid, c in root.students.items():
        data.append({
            "id": cid,
            "name": c._name,
            
        })
    return {"students": data}

@app.post("/student/register")
async def register_student(body: RegisterRequest):
    if body.id in root.students:
        raise HTTPException(status_code=400, detail="Student ID already exists.")
    s = Student(body.id, body.name, hash_password(body.password))
    root.students[body.id] = s
    transaction.commit()
    return {"msg": f"Student {body.name} registered successfully."}

@app.post("/student/login")
async def login_student(body: LoginRequest):
    s = root.students.get(int(body.id))
    if not s:
        raise HTTPException(status_code=404, detail="Student not found.")
    if not verify_password(body.password, s._password):
        raise HTTPException(status_code=401, detail="Invalid password.")
    token = gen_token(body.id)
    return {"access_token": token, "token_type": "token"}

@app.post("/student/logout")
async def logout_student(current: Student = Depends(get_current_student)):
    sid = current._id
    for token, stored_sid in list(root.tokens.items()):
        print("store id,", type(stored_sid), "sid,", type(sid))
        if int(stored_sid) == sid:
            del root.tokens[token]
    transaction.commit()
    return {"msg": "Logged out successfully."}

@app.post("/student/enroll")
async def enroll_course(body: EnrollmentRequest, current: Student = Depends(get_current_student)):
    if body.id not in root.courses:
        raise HTTPException(status_code=404, detail="Course not found.")
    course = root.courses[body.id]
    res = current.enrollCourse(course, body.score)
    if not res:
        return  {"msg": f"Course id: {body.id} already enrolled!"}
    transaction.commit()
    return {"msg": f"Enrolled in course {course._name} with score {body.score}."}

@app.get("/student/enrollinfo")
async def get_enroll_info(current: Student = Depends(get_current_student)):
    data = []
    for e in current._enrolls:
        c = e.getCourse()
        data.append({
            "course_id": c._id,
            "name": c._name,
            "credit": c.getCredit(),
            "score": e.getScore(),
            "grade": e.getGrade()
        })
    return {"enrollments": data}


@app.get("/student/transcript")
async def transcript(current: Student = Depends(get_current_student)):
   
   enrolls = current._enrolls
   rows = []
   total_credits = 0
   total_points = 0
   grade_to_point = {"A":4, "B":3, "C":2, "D":1, "F":0}

   for e in enrolls:
        
        c = e.getCourse()
        g = e.getGrade()
        credit = c.getCredit()
        score = e.getScore()
        rows.append({"id": c._id, "name": c._name, "credit": credit, "score": score, "grade": g})
        total_credits += credit
        total_points += grade_to_point.get(g, 0) * credit

   gpa = total_points / total_credits if total_credits else 0


   return  {"id": current._id, "name": current._name, "enroll": rows, "gpa": round(gpa, 2) }
   return current.printTranscript()

@app.get("/student/transcript/html", response_class=HTMLResponse)
async def transcript(current: Student = Depends(get_current_student)):
    enrolls = current._enrolls
    rows = []
    total_credits = 0
    total_points = 0
    grade_to_point = {"A":4, "B":3, "C":2, "D":1, "F":0}

    for e in enrolls:
        c = e.getCourse()
        g = e.getGrade()
        credit = c.getCredit()
        score = e.getScore()
        rows.append(f"<tr><td>{c._id}</td><td>{c._name}</td><td>{credit}</td><td>{score}</td><td>{g}</td></tr>")
        total_credits += credit
        total_points += grade_to_point.get(g, 0) * credit

    gpa = total_points / total_credits if total_credits else 0

    html = f"""
    <html><head><title>Transcript</title></head><body>
    <h2>Transcript for {current._name} (ID: {current._id})</h2>
    <table border="1" cellpadding="6" cellspacing="0">
      <thead><tr><th>Course ID</th><th>Title</th><th>Credit</th><th>Score</th><th>Grade</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
    <p><b>GPA:</b> {gpa:.2f}</p>
    </body></html>
    """
    return HTMLResponse(content=html)

@app.get("/course")
async def get_all_courses():
    data = []
    for cid, c in root.courses.items():
        data.append({
            "id": cid,
            "name": c._name,
            "credit": c.getCredit(),
            "gradeSchema": c.getGradeSchema()
        })
    return {"courses": data}

@app.get("/course/html", response_class=HTMLResponse)
async def get_courses_html():
    rows = []
    for cid, c in root.courses.items():
        rows.append(f"<tr><td>{cid}</td><td>{c._name}</td><td>{c.getCredit()}</td></tr>")
    html = f"""
    <html><head><title>Courses</title></head><body>
    <h2>Course List</h2>
    <table border="1" cellpadding="6" cellspacing="0">
    <thead><tr><th>ID</th><th>Name</th><th>Credit</th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
    </table>
    </body></html>
    """
    return HTMLResponse(content=html)

@app.post("/course/new")
async def new_course(body: NewCourseRequest):
    if body.id in root.courses:
        raise HTTPException(status_code=400, detail="Course already exists.")
    c = Course(body.id, body.name, body.credit)

    if body.gradeSchema:
        c.setGradeSchema(body.gradeSchema)
    
    elif (not body.gradeSchema or len(body.gradeSchema) == 0):
        c.setGradeSchema(  
            [
                {"Grade": "A", "min": 90, "max": 100},
                {"Grade": "B", "min": 80, "max": 89},
                {"Grade": "C", "min": 70, "max": 79},
                {"Grade": "D", "min": 60, "max": 69},
                {"Grade": "F", "min": 0, "max": 59},
            ]
            )

    root.courses[body.id] = c
    transaction.commit()
    return {"msg": f"Course {body.name} added successfully."}
