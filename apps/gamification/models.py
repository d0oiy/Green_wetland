from django.db import models
from django.conf import settings

LEVEL_THRESHOLDS = [
    (1, 'Wetland Beginner', 0, 199),
    (2, 'Nature Explorer', 200, 499),
    (3, 'Eco Observer', 500, 899),
    (4, 'Wetland Guardian', 900, 1399),
    (5, 'Eco Champion', 1400, 999999),
]

class StudentProgress(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='progress')
    total_xp = models.PositiveIntegerField('Total XP', default=0)
    current_level = models.PositiveSmallIntegerField('Tingkat Level', default=1)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Progres Siswa'
        verbose_name_plural = 'Progres Siswa'

    def __str__(self):
        return f"{self.user.username} - {self.level_name} ({self.total_xp} XP)"

    @property
    def level_name(self):
        for lvl, name, min_xp, max_xp in LEVEL_THRESHOLDS:
            if lvl == self.current_level:
                return name
        return 'Wetland Beginner'

    @property
    def next_level_info(self):
        for idx, (lvl, name, min_xp, max_xp) in enumerate(LEVEL_THRESHOLDS):
            if lvl == self.current_level:
                if idx + 1 < len(LEVEL_THRESHOLDS):
                    next_lvl, next_name, next_min, _ = LEVEL_THRESHOLDS[idx + 1]
                    needed = next_min - self.total_xp
                    span = next_min - min_xp
                    current_in_span = max(0, self.total_xp - min_xp)
                    percent = min(100, int((current_in_span / span) * 100)) if span > 0 else 100
                    return {
                        'level': next_lvl,
                        'name': next_name,
                        'xp_needed': max(0, needed),
                        'threshold': next_min,
                        'percent': percent,
                        'is_max': False
                    }
                else:
                    return {
                        'level': self.current_level,
                        'name': name,
                        'xp_needed': 0,
                        'threshold': max_xp,
                        'percent': 100,
                        'is_max': True
                    }
        return {'level': 1, 'name': 'Wetland Beginner', 'xp_needed': 200, 'threshold': 200, 'percent': 0, 'is_max': False}

    def update_level_based_on_xp(self):
        for lvl, name, min_xp, max_xp in LEVEL_THRESHOLDS:
            if min_xp <= self.total_xp <= max_xp:
                self.current_level = lvl
                break
        self.save(update_fields=['total_xp', 'current_level', 'updated_at'])


class XPTransaction(models.Model):
    SOURCE_CHOICES = [
        ('lesson', 'Penyelesaian Materi'),
        ('game', 'Eco Challenge Game'),
        ('quiz', 'Kuis Pemahaman'),
        ('mission', 'Eco Mission Lingkungan'),
        ('bonus', 'Bonus / Pencapaian'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='xp_transactions')
    amount = models.PositiveIntegerField('Jumlah XP')
    reason = models.CharField('Alasan Pemberian XP', max_length=255)
    source_type = models.CharField('Sumber Aktivitas', max_length=20, choices=SOURCE_CHOICES)
    source_id = models.CharField('ID Referensi Sumber', max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Transaksi XP'
        verbose_name_plural = 'Transaksi XP'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'source_type', 'source_id'],
                name='unique_user_source_xp'
            )
        ]

    def __str__(self):
        return f"+{self.amount} XP: {self.user.username} ({self.reason})"


class Badge(models.Model):
    slug = models.SlugField('Slug', unique=True, max_length=50)
    name = models.CharField('Nama Lencana', max_length=100)
    description = models.TextField('Deskripsi & Kriteria')
    icon_name = models.CharField('Nama Icon Lucide', max_length=50, default='award')
    xp_bonus = models.PositiveIntegerField('Bonus XP', default=50)
    order = models.PositiveSmallIntegerField('Urutan Tampilan', default=1)

    class Meta:
        verbose_name = 'Lencana Prestasi (Badge)'
        verbose_name_plural = 'Lencana Prestasi (Badges)'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class StudentBadge(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='earned_badges')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, related_name='awarded_to')
    unlocked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Lencana Siswa'
        verbose_name_plural = 'Lencana Siswa'
        constraints = [
            models.UniqueConstraint(fields=['user', 'badge'], name='unique_student_badge')
        ]
        ordering = ['-unlocked_at']

    def __str__(self):
        return f"{self.user.username} - {self.badge.name}"
