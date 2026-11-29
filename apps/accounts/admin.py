from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, StudentProfile

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'full_name', 'email', 'school_name', 'grade_level', 'avatar_preset', 'is_staff']
    list_filter = ['grade_level', 'is_staff', 'is_superuser', 'date_joined']
    search_fields = ['username', 'full_name', 'email', 'school_name']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Informasi Siswa Green Wetland', {
            'fields': ('full_name', 'school_name', 'grade_level', 'avatar_preset', 'bio'),
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informasi Siswa Green Wetland', {
            'fields': ('full_name', 'school_name', 'grade_level', 'avatar_preset'),
        }),
    )

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'city', 'favorite_wetland_type', 'created_at']
    search_fields = ['user__username', 'user__full_name', 'city']
    list_filter = ['city']
