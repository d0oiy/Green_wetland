from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import EcoMission, MissionCompletion
from apps.gamification.models import StudentProgress

User = get_user_model()

class MissionsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='gina_smp', password='Password123!', full_name='Gina')
        StudentProgress.objects.create(user=self.user)
        self.client.login(username='gina_smp', password='Password123!')

        self.mission = EcoMission.objects.create(
            title='Kurangi Sampah Plastik',
            slug='kurangi-sampah-plastik',
            category='waste',
            difficulty='easy',
            learning_objective='Mengurangi plastik',
            instructions='Bawa tumbler 3 hari',
            xp_reward=50
        )

    def test_mission_submission(self):
        payload = {
            'action_taken': 'Saya membawa botol minum guna ulang ke sekolah.',
            'student_reflection': 'Tindakan ini sangat mudah dan mengurangi sampah plastik harian saya.'
        }
        resp = self.client.post(reverse('missions:submit', kwargs={'slug': self.mission.slug}), payload, follow=True)
        self.assertEqual(resp.status_code, 200)

        completion = MissionCompletion.objects.filter(user=self.user, mission=self.mission).first()
        self.assertIsNotNone(completion)
        self.assertEqual(completion.xp_awarded, 50)

        # Check XP awarded to student
        progress = StudentProgress.objects.get(user=self.user)
        self.assertGreaterEqual(progress.total_xp, 50)
