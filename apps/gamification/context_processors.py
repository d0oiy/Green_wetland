from .models import StudentProgress

def student_gamification_context(request):
    if request.user.is_authenticated:
        progress, _ = StudentProgress.objects.get_or_create(user=request.user)
        return {
            'student_progress': progress,
            'student_level_info': progress.next_level_info,
            'user_earned_badge_ids': set(request.user.earned_badges.values_list('badge_id', flat=True)),
        }
    return {
        'student_progress': None,
        'student_level_info': None,
        'user_earned_badge_ids': set(),
    }
