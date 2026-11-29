from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import LearningModule, Lesson, LessonProgress
from apps.gamification.models import StudentProgress, XPTransaction

User = get_user_model()

class LearningTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='citra_smp',
            password='Password123!',
            full_name='Citra Dewi'
        )
        StudentProgress.objects.create(user=self.user)
        self.client.login(username='citra_smp', password='Password123!')

        self.module = LearningModule.objects.create(
            title='Mengenal Ekosistem Lahan Basah',
            slug='mengenal-ekosistem-lahan-basah',
            order=1,
            short_description='Pengantar lahan basah'
        )
        self.lesson1 = Lesson.objects.create(
            module=self.module,
            title='Pelajaran 1: Pengertian',
            slug='pengertian-lahan-basah',
            order=1,
            estimated_minutes=10,
            xp_reward=40,
            introduction='Pengantar materi',
            content_html='<p>Isi materi</p>'
        )
        self.lesson2 = Lesson.objects.create(
            module=self.module,
            title='Pelajaran 2: Karakteristik',
            slug='karakteristik-lahan-basah',
            order=2,
            estimated_minutes=10,
            xp_reward=40,
            introduction='Pengantar materi 2',
            content_html='<p>Isi materi 2</p>'
        )

    def test_lesson_detail_view(self):
        resp = self.client.get(self.lesson1.get_absolute_url())
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Pelajaran 1: Pengertian')

    def test_complete_lesson_awards_xp_and_prevents_duplicate(self):
        # First completion
        resp1 = self.client.post(reverse('learning:complete_lesson', kwargs={'lesson_id': self.lesson1.id}), follow=True)
        self.assertEqual(resp1.status_code, 200)

        progress = StudentProgress.objects.get(user=self.user)
        self.assertEqual(progress.total_xp, 40)
        self.assertTrue(LessonProgress.objects.filter(user=self.user, lesson=self.lesson1, completed=True).exists())

        # Second completion attempt should not give duplicate XP
        resp2 = self.client.post(reverse('learning:complete_lesson', kwargs={'lesson_id': self.lesson1.id}), follow=True)
        self.assertEqual(resp2.status_code, 200)

        progress.refresh_from_db()
        self.assertEqual(progress.total_xp, 40)  # XP remains 40, no duplicate!
        self.assertEqual(XPTransaction.objects.filter(user=self.user, source_type='lesson', source_id=str(self.lesson1.id)).count(), 1)
