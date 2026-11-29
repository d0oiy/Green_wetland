from django.contrib import admin
from .models import EcoMission, MissionCompletion

@admin.register(EcoMission)
class EcoMissionAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'difficulty', 'xp_reward', 'badge_reward', 'order']
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ['category', 'difficulty']
    search_fields = ['title', 'learning_objective', 'instructions']

@admin.register(MissionCompletion)
class MissionCompletionAdmin(admin.ModelAdmin):
    list_display = ['user', 'mission', 'xp_awarded', 'completed_at']
    list_filter = ['mission', 'completed_at']
    search_fields = ['user__username', 'mission__title', 'action_taken', 'student_reflection']
    readonly_fields = ['completed_at']
