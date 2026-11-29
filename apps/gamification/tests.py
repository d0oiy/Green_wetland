from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import StudentProgress, Badge, StudentBadge, XPTransaction
from .services import award_xp, evaluate_student_badges

User = get_user_model()

class GamificationTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='eko_smp', password='Password123!', full_name='Eko')
        self.progress = StudentProgress.objects.create(user=self.user)
        self.badge_first = Badge.objects.create(
            slug='first-explorer',
            name='First Explorer',
            description='Aktivitas pertama',
            xp_bonus=50,
            order=1
        )

    def test_level_progression_thresholds(self):
        # 0 XP -> Level 1 (Wetland Beginner)
        self.assertEqual(self.progress.current_level, 1)
        self.assertEqual(self.progress.level_name, 'Wetland Beginner')

        # +250 XP -> Level 2 (Nature Explorer)
        award_xp(self.user, 250, 'Aktivitas Belajar', 'lesson', '1')
        self.progress.refresh_from_db()
        self.assertEqual(self.progress.current_level, 2)
        self.assertEqual(self.progress.level_name, 'Nature Explorer')

        # +350 XP -> Total 600 XP -> Level 3 (Eco Observer)
        award_xp(self.user, 350, 'Aktivitas Belajar', 'lesson', '2')
        self.progress.refresh_from_db()
        self.assertEqual(self.progress.current_level, 3)
        self.assertEqual(self.progress.level_name, 'Eco Observer')

        # +400 XP -> Total 1000 XP -> Level 4 (Wetland Guardian)
        award_xp(self.user, 400, 'Aktivitas Belajar', 'lesson', '3')
        self.progress.refresh_from_db()
        self.assertEqual(self.progress.current_level, 4)
        self.assertEqual(self.progress.level_name, 'Wetland Guardian')

        # +500 XP -> Total 1500 XP -> Level 5 (Eco Champion)
        award_xp(self.user, 500, 'Aktivitas Belajar', 'lesson', '4')
        self.progress.refresh_from_db()
        self.assertEqual(self.progress.current_level, 5)
        self.assertEqual(self.progress.level_name, 'Eco Champion')

    def test_badge_auto_unlock_and_bonus_xp(self):
        # When an activity occurs, first-explorer should unlock
        award_xp(self.user, 40, 'Pelajaran pertama', 'lesson', 'les_1')
        
        has_badge = StudentBadge.objects.filter(user=self.user, badge=self.badge_first).exists()
        self.assertTrue(has_badge)
        
        # Total XP should include 40 lesson XP + 50 badge bonus XP = 90 XP
        self.progress.refresh_from_db()
        self.assertEqual(self.progress.total_xp, 90)
