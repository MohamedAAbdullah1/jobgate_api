from django.contrib import admin
from .models import Job, Application, ContactMessage


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['job_id', 'title', 'company', 'status', 'job_type', 'experience', 'salary', 'posted_by', 'created_at']
    list_filter = ['status', 'job_type', 'created_at']
    search_fields = ['title', 'company', 'job_id', 'description']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'status', 'applied_at']
    list_filter = ['status', 'applied_at']
    search_fields = ['user__username', 'job__title']
    ordering = ['-applied_at']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    list_filter = ['subject', 'created_at']
    search_fields = ['name', 'email', 'message']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
