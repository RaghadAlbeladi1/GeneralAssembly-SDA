from django.contrib import admin
from .models import Note, Reminder, Photo, Tag

# Register your models here.
@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'id', 'user')
    list_filter = ('title', 'user')
    search_fields = ('title', 'description')
    ordering = ('title',)
    filter_horizontal = ('tags',) 

admin.site.register(Reminder)
admin.site.register(Photo)
admin.site.register(Tag)