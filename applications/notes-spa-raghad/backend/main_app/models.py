from django.db import models
from django.contrib.auth.models import User

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=20, default="#3498db")

    def __str__(self):
        return self.name

class Note(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    tags = models.ManyToManyField(Tag, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Reminder(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    reminder_date = models.DateTimeField()
    note = models.ForeignKey(Note, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Photo(models.Model):
    url = models.TextField()
    title = models.CharField(max_length=250, blank=True, default="")
    created_at = models.DateField(auto_now_add=True, null=True)
    updated_at = models.DateField(auto_now=True, null=True)
    note = models.OneToOneField(Note, on_delete=models.CASCADE)

    def __str__(self):
        return f"Photo for note_id: {self.note.id} @{self.url}"