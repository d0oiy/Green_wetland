from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from .models import LearningModule, Lesson, LessonProgress
from apps.gamification.services import award_xp, evaluate_student_badges

def academy_index_view(request):
    modules = LearningModule.objects.prefetch_related('lessons').all()
    user_progress_data = []

    for mod in modules:
        total = mod.lessons.count()
        percent = mod.completion_percentage_for_user(request.user) if request.user.is_authenticated else 0
        user_progress_data.append({
            'module': mod,
            'total_lessons': total,
            'percent': percent,
        })

    context = {
        'modules_data': user_progress_data,
    }
    return render(request, 'learning/academy_index.html', context)


def module_detail_view(request, slug):
    module = get_object_or_404(LearningModule.objects.prefetch_related('lessons'), slug=slug)
    lessons = module.lessons.all()

    completed_ids = set()
    if request.user.is_authenticated:
        completed_ids = set(LessonProgress.objects.filter(
            user=request.user,
            lesson__module=module,
            completed=True
        ).values_list('lesson_id', flat=True))

    lesson_items = []
    for les in lessons:
        lesson_items.append({
            'lesson': les,
            'is_completed': les.id in completed_ids,
        })

    percent = module.completion_percentage_for_user(request.user) if request.user.is_authenticated else 0

    context = {
        'module': module,
        'lesson_items': lesson_items,
        'completion_percent': percent,
    }
    return render(request, 'learning/module_detail.html', context)


def lesson_detail_view(request, module_slug, lesson_slug):
    module = get_object_or_404(LearningModule, slug=module_slug)
    lesson = get_object_or_404(Lesson, module=module, slug=lesson_slug)

    is_completed = False
    if request.user.is_authenticated:
        is_completed = LessonProgress.objects.filter(user=request.user, lesson=lesson, completed=True).exists()

    all_lessons = list(module.lessons.all())
    completed_ids = set()
    if request.user.is_authenticated:
        completed_ids = set(LessonProgress.objects.filter(
            user=request.user,
            lesson__module=module,
            completed=True
        ).values_list('lesson_id', flat=True))

    context = {
        'module': module,
        'lesson': lesson,
        'is_completed': is_completed,
        'all_lessons': all_lessons,
        'completed_ids': completed_ids,
        'next_lesson': lesson.get_next_lesson(),
        'prev_lesson': lesson.get_prev_lesson(),
    }
    return render(request, 'learning/lesson_detail.html', context)


@login_required
def complete_lesson_action(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    user = request.user

    progress_obj, created = LessonProgress.objects.get_or_create(
        user=user,
        lesson=lesson,
        defaults={'completed': True, 'completed_at': timezone.now()}
    )
    if not created and not progress_obj.completed:
        progress_obj.completed = True
        progress_obj.completed_at = timezone.now()
        progress_obj.save(update_fields=['completed', 'completed_at'])

    # Award XP safely (duplicate prevented via unique constraint on source_type + source_id)
    reward_result = award_xp(
        user=user,
        amount=lesson.xp_reward,
        reason=f"Menyelesaikan Pelajaran: {lesson.title}",
        source_type='lesson',
        source_id=lesson.id
    )

    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
        return JsonResponse({
            'success': True,
            'xp_awarded': reward_result['xp_added'],
            'already_awarded': reward_result['already_awarded'],
            'total_xp': reward_result['new_total'],
            'level_up': reward_result['level_up'],
            'badges_unlocked': reward_result['badges_unlocked'],
        })

    if reward_result['xp_added'] > 0:
        msg = f"Selamat! Kamu menyelesaikan pelajaran '{lesson.title}' dan mendapatkan +{reward_result['xp_added']} XP!"
        if reward_result['level_up']:
            msg += f" Naik Level ke Level {reward_result['new_level']}!"
        messages.success(request, msg)
    else:
        messages.info(request, f"Pelajaran '{lesson.title}' telah kamu selesaikan sebelumnya.")

    next_lesson = lesson.get_next_lesson()
    if next_lesson:
        return redirect(next_lesson.get_absolute_url())
    return redirect(lesson.module.get_absolute_url())
