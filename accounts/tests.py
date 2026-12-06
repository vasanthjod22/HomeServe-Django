from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class CustomerRegistrationTests(TestCase):
    def test_valid_customer_registration_creates_user_and_profile(self):
        response = self.client.post(
            reverse('register_customer'),
            {
                'username': 'Junaid',
                'email': 'junaid.prop@gmail.com',
                'first_name': 'Junaid',
                'last_name': 'Test',
                'password': 'password123',
                'confirm_password': 'password123',
                'phone': '9876543210',
                'city': 'Mumbai',
                'address': '123 Main St',
            },
        )
        self.assertRedirects(response, reverse('service_list'))
        user = User.objects.get(username='Junaid')
        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertTrue(hasattr(user, 'customer_profile'))

    def test_mismatched_passwords_display_error(self):
        response = self.client.post(
            reverse('register_customer'),
            {
                'username': 'Junaid',
                'email': 'junaid.prop@gmail.com',
                'password': 'password123',
                'confirm_password': 'password456',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'alert-danger')
        self.assertContains(response, 'Passwords do not match!')

    def test_short_password_displays_field_error(self):
        response = self.client.post(
            reverse('register_customer'),
            {
                'username': 'Junaid',
                'email': 'junaid.prop@gmail.com',
                'password': '123',
                'confirm_password': '123',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'alert-danger')
        self.assertContains(response, 'at least 6 characters')
