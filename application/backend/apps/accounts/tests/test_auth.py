from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountFlowTests(TestCase):
    def test_registration_creates_user_with_hashed_password_and_redirects(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "email": "Person@example.com",
                "password1": "LongSafePass123!",
                "password2": "LongSafePass123!",
            },
        )

        self.assertRedirects(response, reverse("accounts:dashboard"))
        user = get_user_model().objects.get(email="person@example.com")
        self.assertTrue(user.check_password("LongSafePass123!"))
        self.assertNotEqual(user.password, "LongSafePass123!")
        self.assertTrue(user.is_authenticated)

    def test_duplicate_email_is_rejected(self):
        get_user_model().objects.create_user(
            email="person@example.com", password="LongSafePass123!"
        )

        response = self.client.post(
            reverse("accounts:register"),
            {
                "email": "PERSON@example.com",
                "password1": "LongSafePass123!",
                "password2": "LongSafePass123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already registered")
        self.assertEqual(get_user_model().objects.count(), 1)

    def test_login_rejects_invalid_credentials(self):
        get_user_model().objects.create_user(
            email="person@example.com", password="LongSafePass123!"
        )

        response = self.client.post(
            reverse("accounts:login"),
            {"username": "person@example.com", "password": "wrong"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "email or password")

    def test_login_accepts_email_case_insensitively(self):
        get_user_model().objects.create_user(
            email="person@example.com", password="LongSafePass123!"
        )

        response = self.client.post(
            reverse("accounts:login"),
            {"username": "PERSON@example.com", "password": "LongSafePass123!"},
        )

        self.assertRedirects(response, reverse("accounts:dashboard"))

    def test_dashboard_requires_authentication(self):
        response = self.client.get(reverse("accounts:dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('accounts:dashboard')}",
        )

    def test_logout_ends_session(self):
        user = get_user_model().objects.create_user(
            email="person@example.com", password="LongSafePass123!"
        )
        self.client.force_login(user)

        response = self.client.post(reverse("accounts:logout"))

        self.assertRedirects(response, reverse("accounts:login"))
        self.assertNotIn("_auth_user_id", self.client.session)
