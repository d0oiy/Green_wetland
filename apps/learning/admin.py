from django.contrib import admin
from .models import LearningModule, Lesson, LessonProgress

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    fields = ['order', 'title', 'slug', 'estimated_minutes', 'xp_reward']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(LearningModule)
class LearningModuleAdmin(admin.ModelAdmin):
    list_display = ['order', 'title', 'slug', 'color_theme', 'icon']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [LessonInline]
    search_fields = ['title', 'short_description']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'order', 'estimated_minutes', 'xp_reward']
    list_filter = ['module']
    search_fields = ['title', 'introduction', 'content_html']
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('module', 'title', 'slug', 'order', 'estimated_minutes', 'xp_reward'),
        }),
        ('Materi & Konten', {
            'fields': ('introduction', 'content_html', 'did_you_know', 'summary'),
        }),
        ('Cek Pemahaman Interaktif', {
            'fields': ('knowledge_question', 'knowledge_options'),
        }),
    )

@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'completed_at']
    list_filter = ['completed', 'lesson__module']
    search_fields = ['user__username', 'lesson__title']
