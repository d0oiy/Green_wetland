from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from .models import Quiz, Question, AnswerOption, QuizAttempt, StudentAnswer
from apps.gamification.services import award_xp, evaluate_student_badges

def quiz_list_view(request):
    quizzes = Quiz.objects.select_related('module').prefetch_related('questions').all()
    user_status = {}

    if request.user.is_authenticated:
        for q in quizzes:
            best_att = q.best_attempt_for_user(request.user)
            has_passed = q.user_has_passed(request.user)
            user_status[q.id] = {
                'best_attempt': best_att,
                'has_passed': has_passed,
                'attempt_count': q.attempts.filter(user=request.user).count(),
            }

    quiz_cards = []
    for q in quizzes:
        quiz_cards.append({
            'quiz': q,
            'question_count': q.questions.count(),
            'status': user_status.get(q.id),
        })

    context = {
        'quiz_cards': quiz_cards,
    }
    return render(request, 'quizzes/quiz_list.html', context)


def quiz_detail_view(request, slug):
    quiz = get_object_or_404(Quiz.objects.select_related('module').prefetch_related('questions'), slug=slug)
    user_attempts = []
    has_passed = False

    if request.user.is_authenticated:
        user_attempts = quiz.attempts.filter(user=request.user).order_by('-completed_at')[:5]
        has_passed = quiz.user_has_passed(request.user)

    context = {
        'quiz': quiz,
        'user_attempts': user_attempts,
        'has_passed': has_passed,
        'question_count': quiz.questions.count(),
    }
    return render(request, 'quizzes/quiz_detail.html', context)


@login_required
def quiz_take_view(request, slug):
    quiz = get_object_or_404(Quiz.objects.select_related('module').prefetch_related('questions__options'), slug=slug)
    questions = list(quiz.questions.all().order_by('order'))

    if not questions:
        messages.warning(request, "Kuis ini belum memiliki pertanyaan.")
        return redirect('quizzes:detail', slug=slug)

    context = {
        'quiz': quiz,
        'questions': questions,
        'total_questions': len(questions),
    }
    return render(request, 'quizzes/quiz_take.html', context)


@login_required
def quiz_submit_action(request, slug):
    if request.method != 'POST':
        return redirect('quizzes:detail', slug=slug)

    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__options'), slug=slug)
    user = request.user
    questions = quiz.questions.all().order_by('order')

    total_questions = questions.count()
    total_score = 0
    correct_count = 0
    student_answers_to_create = []

    # Authoritative server-side evaluation
    for q in questions:
        chosen_option_id = request.POST.get(f"question_{q.id}")
        selected_option = None
        is_correct = False

        if chosen_option_id:
            try:
                selected_option = q.options.get(id=chosen_option_id)
                if selected_option.is_correct:
                    is_correct = True
                    correct_count += 1
                    total_score += q.points
            except AnswerOption.DoesNotExist:
                pass

        student_answers_to_create.append({
            'question': q,
            'selected_option': selected_option,
            'is_correct': is_correct,
        })

    max_possible_score = sum(q.points for q in questions)
    percentage = (total_score / max_possible_score * 100) if max_possible_score > 0 else 0
    passed = percentage >= quiz.pass_percentage

    with transaction.atomic():
        attempt = QuizAttempt.objects.create(
            user=user,
            quiz=quiz,
            score=total_score,
            total_questions=total_questions,
            correct_answers=correct_count,
            percentage=round(percentage, 1),
            passed=passed,
            completed_at=timezone.now()
        )

        for ans in student_answers_to_create:
            StudentAnswer.objects.create(
                attempt=attempt,
                question=ans['question'],
                selected_option=ans['selected_option'],
                is_correct=ans['is_correct']
            )

        # Award XP if passed (using unique source_id per quiz to prevent infinite re-awarding)
        if passed:
            reward_result = award_xp(
                user=user,
                amount=quiz.xp_reward,
                reason=f"Lulus Kuis: {quiz.title} ({percentage:.1f}%)",
                source_type='quiz',
                source_id=f"quiz_{quiz.slug}"
            )
            attempt.xp_awarded = reward_result['xp_added']
            attempt.save(update_fields=['xp_awarded'])

        evaluate_student_badges(user)

    return redirect('quizzes:result', attempt_id=attempt.id)


@login_required
def quiz_result_view(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt.objects.select_related('quiz', 'user').prefetch_related('student_answers__question__options', 'student_answers__selected_option'),
        id=attempt_id
    )

    # Security rule: Students must only access their own personal assessment records
    if attempt.user != request.user and not request.user.is_staff:
        messages.error(request, "Kamu hanya dapat mengakses riwayat kuis pribadimu.")
        return redirect('quizzes:list')

    # Gather review details
    answers_review = []
    for ans in attempt.student_answers.all().order_by('question__order'):
        correct_opt = ans.question.correct_option()
        answers_review.append({
            'question': ans.question,
            'selected_option': ans.selected_option,
            'correct_option': correct_opt,
            'is_correct': ans.is_correct,
            'explanation': ans.question.explanation,
        })

    context = {
        'attempt': attempt,
        'quiz': attempt.quiz,
        'answers_review': answers_review,
    }
    return render(request, 'quizzes/quiz_result.html', context)
