from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Quiz, Question, AnswerOption, QuizAttempt
from apps.gamification.models import StudentProgress

User = get_user_model()

class QuizzesTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='dina_smp', password='Password123!', full_name='Dina')
        StudentProgress.objects.create(user=self.user)
        self.client.login(username='dina_smp', password='Password123!')

        self.quiz = Quiz.objects.create(
            title='Kuis Ekosistem Rawa',
            slug='kuis-ekosistem-rawa',
            description='Kuis evaluasi',
            xp_reward=60,
            pass_percentage=70
        )
        self.q1 = Question.objects.create(quiz=self.quiz, text='Pertanyaan 1', explanation='Penjelasan 1', order=1, points=10)
        self.opt1_correct = AnswerOption.objects.create(question=self.q1, text='Pilihan Benar', is_correct=True)
        self.opt1_wrong = AnswerOption.objects.create(question=self.q1, text='Pilihan Salah', is_correct=False)

        self.q2 = Question.objects.create(quiz=self.quiz, text='Pertanyaan 2', explanation='Penjelasan 2', order=2, points=10)
        self.opt2_correct = AnswerOption.objects.create(question=self.q2, text='Pilihan Benar 2', is_correct=True)
        self.opt2_wrong = AnswerOption.objects.create(question=self.q2, text='Pilihan Salah 2', is_correct=False)

    def test_quiz_authoritative_scoring_pass(self):
        # Student submits both questions correctly
        payload = {
            f"question_{self.q1.id}": self.opt1_correct.id,
            f"question_{self.q2.id}": self.opt2_correct.id,
        }
        resp = self.client.post(reverse('quizzes:submit', kwargs={'slug': self.quiz.slug}), payload, follow=True)
        self.assertEqual(resp.status_code, 200)

        attempt = QuizAttempt.objects.filter(user=self.user, quiz=self.quiz).first()
        self.assertIsNotNone(attempt)
        self.assertEqual(attempt.score, 20)
        self.assertEqual(attempt.percentage, 100.0)
        self.assertTrue(attempt.passed)
        self.assertEqual(attempt.xp_awarded, 60)

        # Check StudentProgress total XP
        progress = StudentProgress.objects.get(user=self.user)
        self.assertGreaterEqual(progress.total_xp, 60)

    def test_quiz_authoritative_scoring_fail(self):
        # Student submits 1 wrong answer (50% score < 70% pass threshold)
        payload = {
            f"question_{self.q1.id}": self.opt1_correct.id,
            f"question_{self.q2.id}": self.opt1_wrong.id,
        }
        resp = self.client.post(reverse('quizzes:submit', kwargs={'slug': self.quiz.slug}), payload, follow=True)
        self.assertEqual(resp.status_code, 200)

        attempt = QuizAttempt.objects.filter(user=self.user, quiz=self.quiz).first()
        self.assertIsNotNone(attempt)
        self.assertEqual(attempt.percentage, 50.0)
        self.assertFalse(attempt.passed)
        self.assertEqual(attempt.xp_awarded, 0)
