from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView
from django.db.models import Count, Q

from .forms import StudentRegistrationForm, StudentProfileUpdateForm
from apps.gamification.models import StudentProgress, Badge, StudentBadge, XPTransaction
from apps.gamification.services import get_or_create_progress, evaluate_student_badges
from apps.learning.models import LearningModule, Lesson, LessonProgress
from apps.quizzes.models import QuizAttempt
from apps.games.models import GameAttempt
from apps.missions.models import MissionCompletion

class StudentRegisterView(CreateView):
    form_class = StudentRegistrationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:dashboard')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('accounts:dashboard')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        # Initialize student progress record
        get_or_create_progress(user)
        login(self.request, user)
        messages.success(self.request, f"Selamat datang di Green Wetland, {user.get_display_name()}! Mulai petualangan belajarmu sekarang.")
        return redirect(self.success_url)


class StudentLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse('accounts:dashboard')

    def form_valid(self, form):
        messages.success(self.request, f"Selamat datang kembali, {form.get_user().get_display_name()}!")
        return super().form_valid(form)


@login_required
def student_logout_view(request):
    logout(request)
    messages.info(request, "Kamu telah berhasil keluar. Sampai jumpa di petualangan konservasi berikutnya!")
    return redirect('core:landing')


@login_required
def student_profile_view(request):
    if request.method == 'POST':
        form = StudentProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil dan data penjelajah berhasil diperbarui.")
            return redirect('accounts:profile')
    else:
        form = StudentProfileUpdateForm(instance=request.user)

    progress = get_or_create_progress(request.user)
    earned_badge_count = request.user.earned_badges.count()
    completed_lesson_count = request.user.lesson_progress.filter(completed=True).count()

    context = {
        'form': form,
        'progress': progress,
        'earned_badge_count': earned_badge_count,
        'completed_lesson_count': completed_lesson_count,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def student_dashboard_view(request):
    user = request.user
    progress = get_or_create_progress(user)
    evaluate_student_badges(user)

    # 1. Lessons progress
    total_lessons = Lesson.objects.count()
    completed_lessons_qs = LessonProgress.objects.filter(user=user, completed=True)
    completed_lessons_count = completed_lessons_qs.count()
    overall_learning_percent = int((completed_lessons_count / total_lessons) * 100) if total_lessons > 0 else 0

    # Modules overview
    modules = LearningModule.objects.prefetch_related('lessons').all()
    modules_stats = []
    completed_lesson_ids = set(completed_lessons_qs.values_list('lesson_id', flat=True))

    recommended_next_lesson = None
    for m in modules:
        m_lessons = m.lessons.all()
        m_total = m_lessons.count()
        m_completed = sum(1 for les in m_lessons if les.id in completed_lesson_ids)
        m_percent = int((m_completed / m_total) * 100) if m_total > 0 else 0
        modules_stats.append({
            'module': m,
            'total': m_total,
            'completed': m_completed,
            'percent': m_percent,
        })
        if not recommended_next_lesson:
            for les in m_lessons:
                if les.id not in completed_lesson_ids:
                    recommended_next_lesson = les
                    break

    # If all lessons completed, recommend first quiz or latest
    if not recommended_next_lesson and total_lessons > 0:
        recommended_next_lesson = Lesson.objects.first()

    # 2. Gamification badges
    all_badges = Badge.objects.all()
    earned_badge_ids = set(user.earned_badges.values_list('badge_id', flat=True))
    badge_list = []
    for b in all_badges:
        is_earned = b.id in earned_badge_ids
        earned_obj = user.earned_badges.filter(badge=b).first() if is_earned else None
        badge_list.append({
            'badge': b,
            'is_earned': is_earned,
            'unlocked_at': earned_obj.unlocked_at if earned_obj else None,
        })

    # 3. Recent XP Transactions
    recent_xp = user.xp_transactions.order_by('-created_at')[:6]

    # 4. Recent Quizzes & Games
    recent_quizzes = user.quiz_attempts.select_related('quiz').order_by('-completed_at')[:4]
    recent_games = user.game_attempts.select_related('game').order_by('-completed_at')[:4]
    completed_missions = user.mission_completions.select_related('mission').order_by('-completed_at')[:4]

    context = {
        'progress': progress,
        'level_info': progress.next_level_info,
        'total_lessons': total_lessons,
        'completed_lessons_count': completed_lessons_count,
        'overall_learning_percent': overall_learning_percent,
        'modules_stats': modules_stats,
        'recommended_next_lesson': recommended_next_lesson,
        'badge_list': badge_list,
        'earned_badge_count': len(earned_badge_ids),
        'total_badge_count': all_badges.count(),
        'recent_xp': recent_xp,
        'recent_quizzes': recent_quizzes,
        'recent_games': recent_games,
        'completed_missions': completed_missions,
    }
    return render(request, 'accounts/dashboard.html', context)
