from mongoengine import Document, StringField, IntField

class Student(Document):
    studentName = StringField(required=True)
    course = StringField(required=True)
    email = StringField(required=True, unique=True)
    phoneNumber = StringField(required=True)
    username = StringField(required=True, unique=True)
    password = StringField(required=True)
    admissionNo = StringField(required=True)
