from django.test import TestCase
from django.contrib.auth.models import User
from .models import Note, Tag, Reminder, Photo
from datetime import datetime, timedelta

class ModelsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        
        self.tag1 = Tag.objects.create(name='Important', color='#ff0000')
        self.tag2 = Tag.objects.create(name='Work', color='#0000ff')
        self.tag3 = Tag.objects.create(name='Personal', color='#00ff00')
        
        self.note1 = Note.objects.create(
            title='First Note',
            description='This is my first note',
            user=self.user
        )
        self.note2 = Note.objects.create(
            title='Second Note',
            description='This is my second note',
            user=self.user
        )
        
        self.reminder1 = Reminder.objects.create(
            title='Meeting',
            description='Important meeting',
            reminder_date=datetime(2025, 1, 15, 10, 0),
            note=self.note1
        )
        self.reminder2 = Reminder.objects.create(
            title='Call',
            description='Call client',
            reminder_date=datetime(2024, 6, 20, 14, 30),
            note=self.note1
        )
        self.reminder3 = Reminder.objects.create(
            title='Task',
            description='Complete task',
            reminder_date=datetime(2023, 3, 10, 9, 0),
            note=self.note2
        )
        
        self.photo1 = Photo.objects.create(
            note=self.note1,
            url='http://example.com/photo1.jpg',
            title='First Photo'
        )
        self.photo2 = Photo.objects.create(
            note=self.note2,
            url='http://example.com/photo2.jpg',
            title='Second Photo'
        )
        
        self.note1.tags.set([self.tag1, self.tag2])


    def test_user_create(self):
        self.assertEqual(str(self.user), 'testuser')
    
    def test_note_create(self):
        self.assertEqual(str(self.note1), 'First Note')
        self.assertEqual(str(self.note2), 'Second Note')

    def test_tag_create(self):
        self.assertEqual(str(self.tag1), 'Important')
        self.assertEqual(str(self.tag2), 'Work')
        self.assertEqual(str(self.tag3), 'Personal')

    def test_reminder_create(self):
        self.assertEqual(str(self.reminder1), 'Meeting')
        self.assertEqual(str(self.reminder2), 'Call')
        self.assertEqual(str(self.reminder3), 'Task')

    def test_photo_create(self):
        self.assertIn('photo1.jpg', str(self.photo1))
        self.assertIn('photo2.jpg', str(self.photo2))

    
    def test_note_tags_relationship(self):
        self.assertEqual(self.note1.tags.count(), 2)
        self.assertIn(self.tag1, self.note1.tags.all())
        self.assertIn(self.tag2, self.note1.tags.all())

    def test_note_user_relationship(self):
        self.assertEqual(self.note1.user.username, 'testuser')
        self.assertEqual(self.note2.user.username, 'testuser')

    def test_note_reminder_relationship(self):
        self.assertEqual(self.reminder1.note, self.note1)
        self.assertEqual(self.reminder1.title, 'Meeting')
        self.assertEqual(self.reminder2.note, self.note1)
        self.assertEqual(self.reminder2.title, 'Call')
        self.assertEqual(self.reminder3.note, self.note2)
        self.assertEqual(self.reminder3.title, 'Task')

    def test_note_photo_relationship(self):
        self.assertEqual(self.photo1.note, self.note1)
        self.assertEqual(self.photo2.note, self.note2)



    def test_deleting_user_cascades_to_notes(self):
        self.user.delete()
        self.assertEqual(Note.objects.count(), 0)

    def test_deleting_note_cascades_to_reminders(self):
        self.note2.delete()
        self.assertEqual(Reminder.objects.count(), 2)

    def test_deleting_note_cascades_to_photo(self):
        self.note1.delete()
        self.assertEqual(Photo.objects.count(), 1)