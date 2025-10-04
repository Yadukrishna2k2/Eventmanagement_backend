from rest_framework import serializers

class StudentSerializer(serializers.Serializer):
    studentName = serializers.CharField(max_length=100)
    course = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phoneNumber = serializers.CharField(max_length=15)
    username = serializers.CharField(max_length=50)
    password = serializers.CharField(write_only=True)
    admissionNo = serializers.CharField(max_length=50)
