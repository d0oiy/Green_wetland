from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class CustomUser(AbstractUser):
    GRADE_CHOICES = [
        ('7', 'Kelas 7 SMP'),
        ('8', 'Kelas 8 SMP'),
        ('9', 'Kelas 9 SMP'),
        ('other', 'Lainnya / Umum'),
    ]

    AVATAR_PRESETS = [
        ('bekantan', 'Bekantan Kalimantan'),
        ('pesut', 'Pesut Mahakam'),
        ('bangau', 'Burung Bangau Kuntul'),
        ('teratai', 'Teratai Merah'),
        ('bakau', 'Tunas Pohon Bakau'),
    ]

    full_name = models.CharField('Nama Lengkap', max_length=150, blank=True)
    school_name = models.CharField('Nama Sekolah', max_length=150, default='SMP Negeri di Indonesia', blank=True)
    grade_level = models.CharField('Tingkat Kelas', max_length=20, choices=GRADE_CHOICES, default='8')
    avatar_preset = models.CharField('Pilihan Avatar', max_length=30, choices=AVATAR_PRESETS, default='bekantan')
    bio = models.TextField('Catatan Eksplorer / Bio', blank=True)

    class Meta:
        verbose_name = 'Pengguna / Siswa'
        verbose_name_plural = 'Pengguna / Siswa'

    def __str__(self):
        return self.get_display_name()

    def get_display_name(self):
        return self.full_name or self.username


class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='student_profile')
    city = models.CharField('Kota / Kabupaten Asal', max_length=100, default='Kalimantan Selatan', blank=True)
    favorite_wetland_type = models.CharField('Ekosistem Favorit', max_length=100, default='Lahan Gambut & Mangrove', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Profil Siswa'
        verbose_name_plural = 'Profil Siswa'

    def __str__(self):
        return f"Profil: {self.user.get_display_name()}"


@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        StudentProfile.objects.create(user=instance)
