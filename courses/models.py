from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from ckeditor.fields import RichTextField
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class CourseContent(models.Model):
    CONTENT_TYPES = (
        ('text', 'Text'),
        ('file', 'File'),
        ('video', 'Video'),
        ('quiz', 'Quiz'),
    )

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='contents')
    content_type = models.CharField(max_length=10, choices=CONTENT_TYPES)
    title = models.CharField(max_length=200)

    # content fields (optional based on type)
  
    text = RichTextField(blank=True, null=True)
    file = models.FileField(upload_to='course_files/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    quiz_data = models.JSONField(blank=True, null=True)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course.title} - {self.title}"
    

class ContentProgress(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    content = models.ForeignKey(
        CourseContent,
        on_delete=models.CASCADE
    )
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('student', 'content')

    def __str__(self):
        return f"{self.student.username} - {self.content.title}"
    
from django.contrib.auth.models import User

class QuizAttempt(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.ForeignKey(CourseContent, on_delete=models.CASCADE)
    answers = models.JSONField()
    score = models.IntegerField()
    total = models.IntegerField()
    passed = models.BooleanField()
    attempted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'content')


