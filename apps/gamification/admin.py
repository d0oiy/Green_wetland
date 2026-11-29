from django.contrib import admin
from .models import StudentProgress, XPTransaction, Badge, StudentBadge

@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'total_xp', 'current_level', 'level_name', 'updated_at']
    list_filter = ['current_level']
    search_fields = ['user__username', 'user__full_name']
    readonly_fields = ['updated_at']

@admin.register(XPTransaction)
class XPTransactionAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'source_type', 'source_id', 'reason', 'created_at']
    list_filter = ['source_type', 'created_at']
    search_fields = ['user__username', 'reason', 'source_id']
    readonly_fields = ['created_at']

@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'xp_bonus', 'icon_name', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']

@admin.register(StudentBadge)
class StudentBadgeAdmin(admin.ModelAdmin):
    list_display = ['user', 'badge', 'unlocked_at']
    list_filter = ['badge', 'unlocked_at']
    search_fields = ['user__username', 'badge__name']
    readonly_fields = ['unlocked_at']
