from rest_framework import serializers
from .models import Enrollment


class MyCourseSerializer(serializers.ModelSerializer):
    course_id = serializers.IntegerField(source='course.id')
    course_title = serializers.CharField(source='course.title')
    course_description = serializers.CharField(source='course.description')

    class Meta:
        model = Enrollment
        fields = [
            'course_id',
            'course_title',
            'course_description',
        ]



class EnrollmentSerializer(serializers.ModelSerializer):
    student_username = serializers.CharField(source='student.username')
    course_title = serializers.CharField(source='course.title')

    class Meta:
        model = Enrollment
        fields = [
            'id',
            'student_username',
            'course_title',
            'approved'
        ]


