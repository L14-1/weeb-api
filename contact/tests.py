from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ContactMessage


class ContactTests(APITestCase):

    def test_contact_message_is_created(self):
        response = self.client.post(reverse('contact'), {
            'first_name': 'Jean',
            'last_name': 'Test',
            'email': 'test@test.com',
            'message': 'bonjour...',
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ContactMessage.objects.count(), 1)


    def test_contact_message_needs_all_fields(self):
        response = self.client.post(reverse('contact'), {
            'first_name': 'Jean',
            'email': 'test@test.com',
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(ContactMessage.objects.count(), 0)
