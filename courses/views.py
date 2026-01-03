from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer
from users.permissions import IsTeacherOrAdmin
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsTeacherOrAdmin

from .models import Course, CourseContent, QuizAttempt
from .serializers import CourseContentSerializer
from users.permissions import IsStudent
from enrollments.models import Enrollment

class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsTeacherOrAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
        
class TeacherCourseView(APIView):
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]

    def get(self, request):
        courses = Course.objects.filter(created_by=request.user)
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
class CourseContentView(APIView):
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]

    def post(self, request, course_id):
        course = Course.objects.get(id=course_id, created_by=request.user)
        serializer = CourseContentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(course=course)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    def get(self, request, course_id):
        contents = CourseContent.objects.filter(course_id=course_id)


        serializer = CourseContentSerializer(contents, many=True)
        return Response(serializer.data)
    
class StudentCourseContentView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def get(self, request, course_id):
        if not Enrollment.objects.filter(
            student=request.user,
            course_id=course_id,
            approved=True
        ).exists():
            return Response({"error": "Not enrolled"}, status=403)

        contents = CourseContent.objects.filter(course_id=course_id)

        response = []

        for c in contents:
            item = {
                "id": c.id,
                "type": c.content_type,
                "title": c.title,
                "text": c.text,
                "video_url": c.video_url,
                "file": c.file.url if c.file else None,
                "quiz": None
            }

            # ✅ ONLY include quiz data when valid
            if c.content_type == "quiz" and c.quiz_data:
                item["quiz"] = c.quiz_data

            response.append(item)

        return Response(response)

    
class QuizAttemptView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, content_id):
        user = request.user
        answers = request.data.get("answers", {})

        content = CourseContent.objects.get(
            id=content_id,
            content_type="quiz"
        )

        # Ensure enrollment approved
        if not Enrollment.objects.filter(
            student=user,
            course=content.course,
            approved=True
        ).exists():
            return Response({"error": "Not enrolled"}, status=403)

        quiz = content.quiz_data
        questions = quiz.get("questions", [])

        score = 0
        result = []

        for idx, q in enumerate(questions):
            correct = q["correct_index"]
            selected = answers.get(str(idx))

            is_correct = selected == correct
            if is_correct:
                score += 1

            result.append({
                "question": q["question"],
                "options": q["options"],
                "correct_index": correct,
                "selected_index": selected,
                "is_correct": is_correct
            })

        return Response({
            "score": score,
            "total": len(questions),
            "details": result
        })
