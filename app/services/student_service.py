# from app.models.student import Student
from bson import ObjectId
from app.db import student_collection


class StudentService:

    @staticmethod
    def create(data):
        import pdb; pdb.set_trace()
        result = student_collection.insert_one(data)
        return str(result.inserted_id)

        # student = Student(**data)
        # student.save()
        # return student

    @staticmethod
    def get(student_id):
        student = student_collection.find_one({
            "_id" : ObjectId(student_id)
        })
        return student


    @staticmethod
    def get_all():
        return list(student_collection.find())


    @staticmethod
    def update(student_id, data):
        student_collection.update_one(
            {"_id" : ObjectId(student_id)},
            {"$set" : data}
        )

        return student_collection.find_one({"_id" : ObjectId(student_id)})


    @staticmethod
    def delete(student_id):
        result = student_collection.delete_one({"_id" : ObjectId(student_id)})
        return result.deleted_count
