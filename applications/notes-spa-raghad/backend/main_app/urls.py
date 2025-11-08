from django.urls import path
from .views import (Home, NotesIndex, NoteDetail, RemindersIndex, ReminderDetail, SetNotePhoto,CreateUserView,
    LoginView,VerifyUserView,TagsIndex,TagDetail,AddTagToNote,RemoveTagFromNote,
    )

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('users/signup/', CreateUserView.as_view(), name='signup'),
    path('users/login/', LoginView.as_view(), name='login'),
    path('users/token/refresh/', VerifyUserView.as_view(), name='token_refresh'),
    path('notes/', NotesIndex.as_view(), name='note-index'),
    path('notes/<int:note_id>/', NoteDetail.as_view(), name='note-detail'),
    path('notes/<int:note_id>/photo/', SetNotePhoto.as_view(), name='note-photo'),
    path('reminders/', RemindersIndex.as_view(), name='reminder-index'),
    path('reminders/<int:reminder_id>/', ReminderDetail.as_view(), name='reminder-detail'),
    path('tags/', TagsIndex.as_view(), name='tag-index'),
    path('tags/<int:tag_id>/', TagDetail.as_view(), name='tag-detail'),
    path('notes/<int:note_id>/associate-tag/<int:tag_id>/', AddTagToNote.as_view(), name='associate-tag'),
    path('notes/<int:note_id>/remove-tag/<int:tag_id>/', RemoveTagFromNote.as_view(), name='remove-tag'),
]