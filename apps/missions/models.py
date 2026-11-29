from django.db import models
from django.conf import settings
from django.urls import reverse
from apps.gamification.models import Badge

class EcoMission(models.Model):
    CATEGORY_CHOICES = [
        ('waste', 'Pilah & Kurangi Sampah Plastik'),
        ('water', 'Konservasi & Hemat Air'),
        ('biodiversity', 'Observasi Tumbuhan & Satwa'),
        ('advocacy', 'Edukasi & Kampanye Peduli Lahan Basah'),
        ('peatland', 'Aksi Peduli Gambut & Mangrove'),
    ]

    DIFFICULTY_CHOICES = [
        ('easy', 'Mudah (Aksi Mandiri)'),
        ('medium', 'Menengah (Eksplorasi Lingkungan)'),
        ('challenge', 'Tantangan Kolaboratif'),
    ]

    title = models.CharField('Judul Misi Lingkungan', max_length=150)
    slug = models.SlugField('Slug Misi', unique=True, max_length=100)
    category = models.CharField('Kategori Misi', max_length=30, choices=CATEGORY_CHOICES, default='waste')
    difficulty = models.CharField('Tingkat Kesulitan', max_length=20, choices=DIFFICULTY_CHOICES, default='easy')
    learning_objective = models.TextField('Tujuan Pembelajaran Karakter Lingkungan')
    instructions = models.TextField('Petunjuk Langkah-Langkah Aksi Nyata')
    xp_reward = models.PositiveIntegerField('Hadiah XP', default=75)
    badge_reward = models.ForeignKey(Badge, on_delete=models.SET_NULL, null=True, blank=True, related_name='awarded_by_missions')
    icon_name = models.CharField('Icon Lucide', max_length=50, default='leaf')
    order = models.PositiveSmallIntegerField('Urutan', default=1)

    class Meta:
        verbose_name = 'Eco Mission'
        verbose_name_plural = 'Eco Missions'
        ordering = ['order', 'title']

    def __str__(self):
        return f"{self.title} (+{self.xp_reward} XP)"

    def is_completed_by(self, user):
        if not user.is_authenticated:
            return False
        return self.completions.filter(user=user).exists()


class MissionCompletion(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mission_completions')
    mission = models.ForeignKey(EcoMission, on_delete=models.CASCADE, related_name='completions')
    action_taken = models.TextField('Tindakan Nyata yang Dilakukan')
    student_reflection = models.TextField('Refleksi & Pelajaran yang Didapat')
    xp_awarded = models.PositiveIntegerField('XP Diperoleh', default=0)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Penyelesaian Misi Lingkungan'
        verbose_name_plural = 'Penyelesaian Misi Lingkungan'
        ordering = ['-completed_at']
        constraints = [
            models.UniqueConstraint(fields=['user', 'mission'], name='unique_user_mission')
        ]

    def __str__(self):
        return f"{self.user.username} menyelesaikan {self.mission.title}"
