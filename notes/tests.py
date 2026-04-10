from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Note

User = get_user_model()

class NoteModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.note = Note.objects.create(
            user=self.user,
            title='Test Note',
            content='This is a test note content.'
        )

    def test_note_creation(self):
        self.assertEqual(self.note.title, 'Test Note')
        self.assertEqual(self.note.content, 'This is a test note content.')
        self.assertEqual(self.note.user, self.user)

    def test_note_str(self):
        self.assertEqual(str(self.note), 'Test Note')

class NoteViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.note = Note.objects.create(
            user=self.user,
            title='Test Note',
            content='This is a test note content.'
        )

    def test_note_list_requires_login(self):
        response = self.client.get(reverse('notes:note_list'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_note_list_logged_in(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('notes:note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Note')

    def test_note_create(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('notes:note_create'), {
            'title': 'New Note',
            'content': 'New content'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after create
        self.assertTrue(Note.objects.filter(title='New Note').exists())
