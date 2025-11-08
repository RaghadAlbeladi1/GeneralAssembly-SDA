from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Note(models.Model):
    THEME_CHOICES = [
        ('note1', 'Beige'),
        ('note2', 'Orange'),
        ('note3', 'Yellow'),
        ('note4', 'Light Yellow'),
    ]
    title = models.CharField(max_length=100)
    content = models.TextField(max_length=250)
    theme = models.CharField(max_length=10, choices=THEME_CHOICES)

    reactions = models.ManyToManyField('Reaction', blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('note-detail', kwargs={'note_id': self.id})
    
class Checklist(models.Model):
    note = models.ForeignKey('Note', on_delete=models.CASCADE, related_name='checklist')
    task = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.task} ({'Done' if self.completed else 'Pending'})"

    class Meta:
        ordering = ['completed']  
class Reaction(models.Model):
    EMOJI_CHOICES = [
        ('❤️', 'Heart'),
        ('👍', 'Like'),
        ('🔥', 'Fire'),
        ('😍', 'Perfect'),
        ('🎉', 'Celebrate'),
    ]
    emoji = models.CharField(max_length=5, choices=EMOJI_CHOICES, unique=True)
    count = models.PositiveIntegerField(default=0) 

    def __str__(self):
        return self.emoji


class Pin(models.Model):
    note = models.OneToOneField('Note', on_delete=models.CASCADE, related_name='pin')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pinned: {self.note.title}"