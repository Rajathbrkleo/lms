from django.contrib import admin
from .models import Course, CourseContent

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by')
    search_fields = ('title',)

@admin.register(CourseContent)
class CourseContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'content_type', 'is_published')
    list_filter = ('is_published', 'content_type', 'course')
    list_editable = ('is_published',)
