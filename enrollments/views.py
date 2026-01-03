from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsStudent, IsTeacherOrAdmin
from .models import Enrollment
from courses.models import Course
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsStudent
from .models import Enrollment
from .serializers import MyCourseSerializer
from users.permissions import IsTeacherOrAdmin
from rest_framework.permissions import IsAuthenticated
from .models import Enrollment
from .serializers import EnrollmentSerializer

class EnrollView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def post(self, request):
        course = Course.objects.get(id=request.data['course_id'])
        Enrollment.objects.create(student=request.user, course=course)
        return Response({"message": "Enrollment request sent"})


class ApproveEnrollmentView(APIView):
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]

    def post(self, request):
        enrollment = Enrollment.objects.get(id=request.data['enrollment_id'])
        enrollment.approved = True
        enrollment.save()
        return Response({"message": "Enrollment approved"})

class MyCoursesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        enrollments = Enrollment.objects.filter(
            student=request.user,
            approved=True
        ).select_related("course")

        data = [
            {
                "course_id": e.course.id,
                "course_title": e.course.title,
                "course_description": e.course.description,
                "enrollment_id": e.id
            }
            for e in enrollments
        ]

        return Response(data)
        

class PendingEnrollmentView(APIView):
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]

    def get(self, request):
        enrollments = Enrollment.objects.filter(
            course__created_by=request.user,
            approved=False
        )
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)


class TeacherApproveEnrollmentView(APIView):
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]

    def post(self, request):
        enrollment_id = request.data.get("enrollment_id")
        enrollment = Enrollment.objects.get(id=enrollment_id)
        enrollment.approved = True
        enrollment.save()
        return Response({"message": "Enrollment approved"})