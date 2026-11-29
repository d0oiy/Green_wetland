from django.contrib import admin
from .models import Game, GameAttempt

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'xp_reward', 'order']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description', 'instructions']

@admin.register(GameAttempt)
class GameAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'game', 'score', 'max_score', 'xp_awarded', 'completed_at']
    list_filter = ['game', 'completed_at']
    search_fields = ['user__username', 'game__title']
    readonly_fields = ['completed_at']
