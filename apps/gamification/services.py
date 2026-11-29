from django.db import transaction
from .models import StudentProgress, XPTransaction, Badge, StudentBadge

def get_or_create_progress(user):
    progress, _ = StudentProgress.objects.get_or_create(user=user)
    return progress

def award_xp(user, amount, reason, source_type, source_id):
    """
    Safely awards XP to a user with atomicity and duplicate prevention.
    Returns: dict(success=bool, already_awarded=bool, new_total=int, level_up=bool, new_level=int, badges_unlocked=list)
    """
    source_id_str = str(source_id)
    with transaction.atomic():
        # Check if already awarded
        if XPTransaction.objects.filter(user=user, source_type=source_type, source_id=source_id_str).exists():
            progress = get_or_create_progress(user)
            return {
                'success': False,
                'already_awarded': True,
                'xp_added': 0,
                'new_total': progress.total_xp,
                'level_up': False,
                'new_level': progress.current_level,
                'badges_unlocked': []
            }

        progress = get_or_create_progress(user)
        old_level = progress.current_level

        # Create XP record
        XPTransaction.objects.create(
            user=user,
            amount=amount,
            reason=reason,
            source_type=source_type,
            source_id=source_id_str
        )

        progress.total_xp += amount
        progress.update_level_based_on_xp()
        level_up = progress.current_level > old_level

        # Check badges
        newly_unlocked_badges = evaluate_student_badges(user)

        return {
            'success': True,
            'already_awarded': False,
            'xp_added': amount,
            'new_total': progress.total_xp,
            'level_up': level_up,
            'new_level': progress.current_level,
            'badges_unlocked': newly_unlocked_badges
        }

def evaluate_student_badges(user):
    """
    Checks real database activity and awards badges that have been earned.
    """
    unlocked = []

    def grant_badge(slug):
        try:
            badge = Badge.objects.get(slug=slug)
            obj, created = StudentBadge.objects.get_or_create(user=user, badge=badge)
            if created:
                unlocked.append(badge)
                # Award badge bonus XP without infinite recursion
                if badge.xp_bonus > 0:
                    badge_source_id = f"badge_{badge.slug}"
                    if not XPTransaction.objects.filter(user=user, source_type='bonus', source_id=badge_source_id).exists():
                        XPTransaction.objects.create(
                            user=user,
                            amount=badge.xp_bonus,
                            reason=f"Bonus Lencana: {badge.name}",
                            source_type='bonus',
                            source_id=badge_source_id
                        )
                        progress = get_or_create_progress(user)
                        progress.total_xp += badge.xp_bonus
                        progress.update_level_based_on_xp()
        except Badge.DoesNotExist:
            pass

    # 1. First Explorer: completed at least 1 lesson, game, or quiz
    has_activity = XPTransaction.objects.filter(user=user).exclude(source_type='bonus').exists()
    if has_activity:
        grant_badge('first-explorer')

    # 2. Flora Detective: completed Flora lesson or flora game
    has_flora_lesson = user.lesson_progress.filter(lesson__module__slug='mengenal-flora-lahan-basah', completed=True).exists()
    has_flora_game = user.game_attempts.filter(game__slug='tebak-spesies', score__gt=0).exists()
    if has_flora_lesson or has_flora_game:
        grant_badge('flora-detective')

    # 3. Fauna Expert: completed Fauna lesson or fauna game
    has_fauna_lesson = user.lesson_progress.filter(lesson__module__slug='mengenal-fauna-lahan-basah', completed=True).exists()
    if has_fauna_lesson:
        grant_badge('fauna-expert')

    # 4. Ecosystem Master: completed habitat or food chain game
    has_chain_game = user.game_attempts.filter(game__slug='susun-rantai-makanan', score__gt=0).exists()
    has_habitat_game = user.game_attempts.filter(game__slug='pasangkan-habitat', score__gt=0).exists()
    if has_chain_game and has_habitat_game:
        grant_badge('ecosystem-master')

    # 5. Conservation Hero: completed Module 4 (Pelestarian) or an Eco Mission
    has_conserv_lesson = user.lesson_progress.filter(lesson__module__slug='pelestarian-ekosistem-lahan-basah', completed=True).exists()
    has_mission = user.mission_completions.exists()
    if has_conserv_lesson or has_mission:
        grant_badge('conservation-hero')

    # 6. Quiz Champion: passed at least 1 quiz with score >= 80%
    has_high_quiz = user.quiz_attempts.filter(percentage__gte=80).exists()
    if has_high_quiz:
        grant_badge('quiz-champion')

    return [b.name for b in unlocked]
