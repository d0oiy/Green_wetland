from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import StudentProgress, Badge, StudentBadge, XPTransaction, LEVEL_THRESHOLDS
from .services import get_or_create_progress, evaluate_student_badges

@login_required
def progress_hub_view(request):
    user = request.user
    progress = get_or_create_progress(user)
    evaluate_student_badges(user)

    # All badges with user earned status
    all_badges = Badge.objects.all().order_by('order')
    earned_dict = {sb.badge_id: sb.unlocked_at for sb in user.earned_badges.all()}

    badges_data = []
    for b in all_badges:
        is_earned = b.id in earned_dict
        badges_data.append({
            'badge': b,
            'is_earned': is_earned,
            'unlocked_at': earned_dict.get(b.id),
        })

    # Levels progression data
    level_list = []
    for lvl, name, min_xp, max_xp in LEVEL_THRESHOLDS:
        is_current = (lvl == progress.current_level)
        is_passed = (progress.total_xp >= min_xp)
        level_list.append({
            'level': lvl,
            'name': name,
            'min_xp': min_xp,
            'max_xp': max_xp if max_xp < 999999 else '1400+',
            'is_current': is_current,
            'is_passed': is_passed,
        })

    # All XP transactions
    transactions = user.xp_transactions.all().order_by('-created_at')

    context = {
        'progress': progress,
        'level_info': progress.next_level_info,
        'level_list': level_list,
        'badges_data': badges_data,
        'transactions': transactions,
        'earned_count': len(earned_dict),
        'total_badges': all_badges.count(),
    }
    return render(request, 'gamification/progress_hub.html', context)
