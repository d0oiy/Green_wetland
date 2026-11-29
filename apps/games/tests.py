import json
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Game, GameAttempt
from apps.gamification.models import StudentProgress

User = get_user_model()

class GamesTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='fajar_smp', password='Password123!', full_name='Fajar')
        StudentProgress.objects.create(user=self.user)
        self.client.login(username='fajar_smp', password='Password123!')

        self.game = Game.objects.create(
            title='Tebak Spesies',
            slug='tebak-spesies',
            description='Game tebak',
            instructions='Petunjuk',
            xp_reward=40,
            order=1
        )

    def test_game_score_submission_api(self):
        payload = {
            'score': 80,
            'max_score': 100
        }
        resp = self.client.post(
            reverse('games:submit_score', kwargs={'slug': self.game.slug}),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['score'], 80)
        # 80% of 40 XP is 32 XP
        self.assertEqual(data['xp_awarded'], 32)

        attempt = GameAttempt.objects.filter(user=self.user, game=self.game).first()
        self.assertIsNotNone(attempt)
        self.assertEqual(attempt.score, 80)
        self.assertEqual(attempt.xp_awarded, 32)
