import persistent

class Course(persistent.Persistent):
    def __init__(self, id, name, credit) -> None:
        super().__init__()
        self._credit = credit
        self._gradeSchema: list[dict] = []
        self._id: int = id
        self._name: str = name

    def getCredit(self):
        return self._credit
    
    def setName(self, name):
        self._name = name

    def printDetail(self, score=None, credit=None):
        detail = f"Id: {self._id}, Course: {self._name}, Credit: {self.getCredit()}, "
        if score:
            detail += f"Score: {score}, "
        if credit:
            detail += f"Credit: {credit}"
        print(detail)

    def scoreGrading(self, score) -> str:
        for obj in self._gradeSchema:
            if score <= obj.get("max") and score >= obj.get("min"):
                return obj.get("Grade")
        return None

    def setGradeSchema(self, gradeSchema: list[dict]) -> None:
        rightFormat = True
        for obj in gradeSchema:
            if not ("Grade" in obj and isinstance(obj["Grade"], str)):
                rightFormat = False
            if not ("min" in obj and isinstance(obj["min"], int)):
                rightFormat = False
            if not ("max" in obj and isinstance(obj["max"], int)):
                rightFormat = False
        if not rightFormat:
            print("Please give valid gradeSchema!")
            return


        self._gradeSchema = gradeSchema

    def getGradeSchema(self):
        return self._gradeSchema



class Student(persistent.Persistent):
    def __init__(self, id, name, password) -> None:
        super().__init__()
        self._enrolls: list[Enrollment] = []
        self._id: int = id
        self._name: str = name
        self._password: str = password


    def login(self):
        pass

    def enrollCourse(self, course, score):
        new_enrollment = Enrollment(course, self, score)
        # print("enrolling new course", new_enrollment.printDetail())
        for e in self._enrolls:
            if course._id == e.getCourse()._id:
                return None
        self._enrolls.append(new_enrollment)
        return new_enrollment 
    
    def getEnrollment(self, course):
        for enroll in self._enrolls:
            if (enroll.getCourse() == course):
                return enroll
            
        return None

    def printTranscript(self):
        creditXgrade = 0.0
        total_credits = 0
        for enroll in self._enrolls:
            grade = 0.0
            match enroll.getGrade():
                case "A": grade = 4.0
                case "B": grade = 3.0
                case "C": grade = 2.0
                case "D": grade = 1.0
                case "F": grade = 0.0
                case _: grade = 0.0

            creditXgrade += enroll.getCourse().getCredit() * grade
            total_credits += enroll.getCourse().getCredit()

        gpa = creditXgrade / total_credits

        return {"id": self._id, "name": self._name, "enroll": self._enrolls, "gpa": round(gpa, 2) }
    
    def setName(self, name):
        self._name = name

class Enrollment(persistent.Persistent):
    def __init__(self, course: Course, student: Student, score) -> None:
        super().__init__()
        self._course: Course = course
        self._score = score
        self._student: Student = student


    def getCourse(self):
        return self._course
    
    def getGrade(self) -> str:
        return self._course.scoreGrading(self._score)
    
    def printDetail(self):
        print("nothing yet")

    def setScore(self, grade):
        self._grade = grade

    def getScore(self):
        return self._score

class Token(persistent.Persistent):
    def __init__(self) -> None:
        self._token: str
        self._student: Student

    def getToken(self):
        return self._token
    
    def getStudent(self):
        return self._student

    
    

    