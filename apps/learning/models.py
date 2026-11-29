from django.db import models
from django.conf import settings
from django.urls import reverse

class LearningModule(models.Model):
    title = models.CharField('Judul Modul', max_length=200)
    slug = models.SlugField('Slug Modul', unique=True, max_length=100)
    order = models.PositiveSmallIntegerField('Urutan', default=1)
    icon = models.CharField('Icon Lucide', max_length=50, default='book-open')
    short_description = models.TextField('Deskripsi Singkat')
    color_theme = models.CharField('Kode Warna Tema', max_length=20, default='#5D866C')
    learning_objectives = models.TextField('Tujuan Pembelajaran (Per Baris)', blank=True)

    class Meta:
        verbose_name = 'Modul Pembelajaran'
        verbose_name_plural = 'Modul Pembelajaran'
        ordering = ['order']

    def __str__(self):
        return f"Modul {self.order}: {self.title}"

    def get_absolute_url(self):
        return reverse('learning:module_detail', kwargs={'slug': self.slug})

    def get_objectives_list(self):
        if not self.learning_objectives:
            return []
        return [line.strip() for line in self.learning_objectives.split('\n') if line.strip()]

    def completion_percentage_for_user(self, user):
        if not user.is_authenticated:
            return 0
        total_lessons = self.lessons.count()
        if total_lessons == 0:
            return 0
        completed = LessonProgress.objects.filter(
            lesson__module=self,
            user=user,
            completed=True
        ).count()
        return int((completed / total_lessons) * 100)


class Lesson(models.Model):
    module = models.ForeignKey(LearningModule, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField('Judul Pelajaran', max_length=200)
    slug = models.SlugField('Slug Pelajaran', max_length=120)
    order = models.PositiveSmallIntegerField('Urutan dalam Modul', default=1)
    estimated_minutes = models.PositiveSmallIntegerField('Estimasi Waktu (Menit)', default=10)
    xp_reward = models.PositiveIntegerField('Hadiah XP', default=50)
    
    introduction = models.TextField('Pengantar Pelajaran')
    content_html = models.TextField('Materi Utama (HTML Terstruktur)')
    did_you_know = models.TextField('Tahukah Kamu? (Fakta Menarik)', blank=True)
    summary = models.TextField('Rangkuman Materi (Poin-Poin)', blank=True)
    
    # Knowledge check question at end of lesson
    knowledge_question = models.CharField('Pertanyaan Cek Pemahaman', max_length=255, blank=True)
    knowledge_options = models.JSONField(
        'Pilihan Jawaban Cek Pemahaman (Format JSON)',
        default=list,
        blank=True,
        help_text='Contoh: [{"text": "Pilihan A", "correct": true, "explanation": "Penjelasan..."}]'
    )

    class Meta:
        verbose_name = 'Materi Pelajaran'
        verbose_name_plural = 'Materi Pelajaran'
        ordering = ['module__order', 'order']
        constraints = [
            models.UniqueConstraint(fields=['module', 'slug'], name='unique_module_lesson_slug')
        ]

    def __str__(self):
        return f"M{self.module.order}.{self.order} - {self.title}"

    def get_absolute_url(self):
        return reverse('learning:lesson_detail', kwargs={'module_slug': self.module.slug, 'lesson_slug': self.slug})

    def get_summary_list(self):
        if not self.summary:
            return []
        return [line.strip() for line in self.summary.split('\n') if line.strip()]

    def is_completed_by(self, user):
        if not user.is_authenticated:
            return False
        return LessonProgress.objects.filter(lesson=self, user=user, completed=True).exists()

    def get_next_lesson(self):
        # Next in same module
        next_in_module = Lesson.objects.filter(module=self.module, order__gt=self.order).order_by('order').first()
        if next_in_module:
            return next_in_module
        # Otherwise first lesson of next module
        next_module = LearningModule.objects.filter(order__gt=self.module.order).order_by('order').first()
        if next_module:
            return next_module.lessons.order_by('order').first()
        return None

    def get_prev_lesson(self):
        prev_in_module = Lesson.objects.filter(module=self.module, order__lt=self.order).order_by('-order').first()
        if prev_in_module:
            return prev_in_module
        prev_module = LearningModule.objects.filter(order__lt=self.module.order).order_by('-order').first()
        if prev_module:
            return prev_module.lessons.order_by('-order').first()
        return None


class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lesson_progress')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='student_progress')
    completed = models.BooleanField('Selesai', default=False)
    completed_at = models.DateTimeField('Waktu Selesai', null=True, blank=True)

    class Meta:
        verbose_name = 'Progres Pelajaran'
        verbose_name_plural = 'Progres Pelajaran'
        constraints = [
            models.UniqueConstraint(fields=['user', 'lesson'], name='unique_user_lesson_progress')
        ]

    def __str__(self):
        status = 'Selesai' if self.completed else 'Sedang Belajar'
        return f"{self.user.username} - {self.lesson.title}: {status}"
