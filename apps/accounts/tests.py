from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from apps.gamification.models import StudentProgress

User = get_user_model()

class AccountsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user_data = {
            'username': 'ahmad_smp',
            'full_name': 'Ahmad Pratama',
            'email': 'ahmad@smp.sch.id',
            'school_name': 'SMPN 1 Banjarmasin',
            'grade_level': '8',
            'avatar_preset': 'bekantan',
            'password1': 'Rahasia123!',
            'password2': 'Rahasia123!',
        }

    def test_student_registration_and_progress_creation(self):
        response = self.client.post(reverse('accounts:register'), self.user_data, follow=True)
        self.assertEqual(response.status_code, 200)
        
        user = User.objects.get(username='ahmad_smp')
        self.assertEqual(user.full_name, 'Ahmad Pratama')
        self.assertEqual(user.school_name, 'SMPN 1 Banjarmasin')
        
        # Check automatic StudentProgress creation
        progress = StudentProgress.objects.get(user=user)
        self.assertEqual(progress.total_xp, 0)
        self.assertEqual(progress.current_level, 1)
        self.assertEqual(progress.level_name, 'Wetland Beginner')

    def test_student_login_and_dashboard_access(self):
        user = User.objects.create_user(
            username='budi_smp',
            password='Password123!',
            full_name='Budi Santoso'
        )
        StudentProgress.objects.create(user=user)

        # Unauthenticated dashboard access redirects to login
        resp_unauth = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(resp_unauth.status_code, 302)

        # Login
        logged_in = self.client.login(username='budi_smp', password='Password123!')
        self.assertTrue(logged_in)

        # Authenticated dashboard access
        resp_auth = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(resp_auth.status_code, 200)
        self.assertContains(resp_auth, 'Budi Santoso')
