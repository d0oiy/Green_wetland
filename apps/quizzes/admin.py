from django.contrib import admin
from .models import Quiz, Question, AnswerOption, QuizAttempt, StudentAnswer

class AnswerOptionInline(admin.TabularInline):
    model = AnswerOption
    extra = 4
    fields = ['order', 'text', 'is_correct']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'quiz', 'order', 'points']
    list_filter = ['quiz']
    search_fields = ['text', 'explanation']
    inlines = [AnswerOptionInline]

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ['order', 'text', 'points']

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'xp_reward', 'pass_percentage', 'time_limit_minutes', 'order']
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ['module']
    search_fields = ['title', 'description']
    inlines = [QuestionInline]

class StudentAnswerInline(admin.TabularInline):
    model = StudentAnswer
    extra = 0
    readonly_fields = ['question', 'selected_option', 'is_correct']
    can_delete = False

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'score', 'percentage', 'passed', 'xp_awarded', 'completed_at']
    list_filter = ['quiz', 'passed', 'completed_at']
    search_fields = ['user__username', 'quiz__title']
    readonly_fields = ['completed_at']
    inlines = [StudentAnswerInline]
