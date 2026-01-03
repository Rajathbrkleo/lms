from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from enrollments.views import MyCoursesView
from courses.views import QuizAttemptView

from courses.views import (
    CourseListCreateView,
    TeacherCourseView,
    CourseContentView,
    StudentCourseContentView
)
from enrollments.views import (
    EnrollView,
    PendingEnrollmentView,
    TeacherApproveEnrollmentView
)
from users.views import UserRoleView

def home(request):
    return HttpResponse("LMS Backend Running")

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    # AUTH
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
    path('api/user-role/', UserRoleView.as_view()),

    # COURSES
    path('api/courses/', CourseListCreateView.as_view()),
    path('api/teacher/courses/', TeacherCourseView.as_view()),
    path('api/teacher/course/<int:course_id>/content/', CourseContentView.as_view()),

    # ENROLLMENTS
    path('api/enroll/', EnrollView.as_view()),
    path('api/teacher/enrollments/pending/', PendingEnrollmentView.as_view()),
    path('api/teacher/enrollments/approve/', TeacherApproveEnrollmentView.as_view()),
    path('api/student/course/<int:course_id>/contents/', StudentCourseContentView.as_view()),
    path('api/my-courses/', MyCoursesView.as_view()),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path(  'api/quiz/<int:content_id>/attempt/',  QuizAttemptView.as_view()),


]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)