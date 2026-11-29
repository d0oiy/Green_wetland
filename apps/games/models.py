from django.db import models
from django.conf import settings
from django.urls import reverse

class Game(models.Model):
    title = models.CharField('Nama Game', max_length=150)
    slug = models.SlugField('Slug Game', unique=True, max_length=100)
    description = models.TextField('Deskripsi Game')
    instructions = models.TextField('Petunjuk Bermain (Cara Main)')
    xp_reward = models.PositiveIntegerField('Hadiah XP Maksimal', default=40)
    icon_name = models.CharField('Icon Lucide', max_length=50, default='gamepad-2')
    order = models.PositiveSmallIntegerField('Urutan', default=1)

    class Meta:
        verbose_name = 'Eco Challenge Game'
        verbose_name_plural = 'Eco Challenge Games'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('games:play', kwargs={'slug': self.slug})


class GameAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='game_attempts')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='attempts')
    score = models.PositiveIntegerField('Skor Perolehan')
    max_score = models.PositiveIntegerField('Skor Maksimal')
    xp_awarded = models.PositiveIntegerField('XP yang Diberikan', default=0)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Riwayat Permainan'
        verbose_name_plural = 'Riwayat Permainan'
        ordering = ['-completed_at']

    def __str__(self):
        return f"{self.user.username} - {self.game.title}: {self.score}/{self.max_score} (+{self.xp_awarded} XP)"
