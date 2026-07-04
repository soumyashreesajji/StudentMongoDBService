from mongoengine import *
from app.models.base import BaseDocument

class student(BaseDocument):

    person_id = StringField(required=True)
    student_number = StringField(required=True, unique=True)
    admission_date = DateField()
    academic_status = StringField()
    program_id = IntField()
    current_semester_id = IntField()

    meta = {
        "collection" : "students"
    }


