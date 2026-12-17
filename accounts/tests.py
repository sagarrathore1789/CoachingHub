
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class AccountsTests(TestCase):

    def test_register_page_opens(self):

        response = self.client.get(
            reverse('register')
        )

        self.assertEqual(response.status_code, 200)

    def test_login_page_opens(self):

        response = self.client.get(
            reverse('login')
        )

        self.assertEqual(response.status_code, 200)

    def test_user_registration(self):

        response = self.client.post(
            reverse('register'),
            {
                'username': 'testuser',
                'email': 'test@example.com',
                'password1': 'TestPassword123!Secure',
                'password2': 'TestPassword123!Secure',
            }
        )

        self.assertTrue(
            User.objects.filter(username='testuser').exists()
        )

    def test_user_login(self):

        User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!Secure'
        )

        response = self.client.post(
            reverse('login'),
            {
                'username': 'testuser',
                'password': 'TestPassword123!Secure',
            }
        )

        self.assertEqual(response.status_code, 302)
