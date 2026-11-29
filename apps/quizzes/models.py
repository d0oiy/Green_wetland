from django.db import models
from django.conf import settings
from django.urls import reverse
from apps.learning.models import LearningModule

class Quiz(models.Model):
    title = models.CharField('Judul Kuis', max_length=150)
    slug = models.SlugField('Slug Kuis', unique=True, max_length=100)
    module = models.ForeignKey(LearningModule, on_delete=models.SET_NULL, null=True, blank=True, related_name='quizzes')
    description = models.TextField('Deskripsi & Petunjuk Kuis')
    xp_reward = models.PositiveIntegerField('Hadiah XP Kelulusan', default=60)
    pass_percentage = models.PositiveSmallIntegerField('Batas Kelulusan (%)', default=70)
    time_limit_minutes = models.PositiveSmallIntegerField('Batas Waktu (Menit)', default=10)
    order = models.PositiveSmallIntegerField('Urutan', default=1)

    class Meta:
        verbose_name = 'Kuis Pengetahuan'
        verbose_name_plural = 'Kuis Pengetahuan'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('quizzes:detail', kwargs={'slug': self.slug})

    def question_count(self):
        return self.questions.count()

    def user_has_passed(self, user):
        if not user.is_authenticated:
            return False
        return self.attempts.filter(user=user, passed=True).exists()

    def best_attempt_for_user(self, user):
        if not user.is_authenticated:
            return None
        return self.attempts.filter(user=user).order_by('-percentage', '-completed_at').first()


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField('Teks Pertanyaan')
    explanation = models.TextField('Penjelasan / Pembahasan Jawaban Benar')
    order = models.PositiveSmallIntegerField('Nomor Urut', default=1)
    points = models.PositiveSmallIntegerField('Poin Soal', default=10)

    class Meta:
        verbose_name = 'Butir Soal Kuis'
        verbose_name_plural = 'Butir Soal Kuis'
        ordering = ['order']

    def __str__(self):
        return f"{self.quiz.title} - No.{self.order}: {self.text[:50]}..."

    def correct_option(self):
        return self.options.filter(is_correct=True).first()


class AnswerOption(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField('Pilihan Jawaban', max_length=255)
    is_correct = models.BooleanField('Kunci Jawaban Benar', default=False)
    order = models.PositiveSmallIntegerField('Urutan Pilihan', default=1)

    class Meta:
        verbose_name = 'Pilihan Jawaban'
        verbose_name_plural = 'Pilihan Jawaban'
        ordering = ['order']

    def __str__(self):
        mark = "✓" if self.is_correct else "✗"
        return f"[{mark}] {self.text}"


class QuizAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    score = models.PositiveIntegerField('Total Poin Diperoleh')
    total_questions = models.PositiveIntegerField('Total Soal')
    correct_answers = models.PositiveIntegerField('Jumlah Benar')
    percentage = models.FloatField('Persentase Nilai (%)')
    passed = models.BooleanField('Lulus Kuis', default=False)
    xp_awarded = models.PositiveIntegerField('XP Diberikan', default=0)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Hasil Pengerjaan Kuis'
        verbose_name_plural = 'Hasil Pengerjaan Kuis'
        ordering = ['-completed_at']

    def __str__(self):
        status = 'LULUS' if self.passed else 'BELUM LULUS'
        return f"{self.user.username} - {self.quiz.title}: {self.percentage:.1f}% ({status})"


class StudentAnswer(models.Model):
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='student_answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(AnswerOption, on_delete=models.CASCADE, null=True, blank=True)
    is_correct = models.BooleanField('Benar', default=False)

    class Meta:
        verbose_name = 'Jawaban Siswa'
        verbose_name_plural = 'Jawaban Siswa'

    def __str__(self):
        return f"{self.attempt.user.username} - Soal {self.question.order}: {'Benar' if self.is_correct else 'Salah'}"
