from django.urls import path
from . import views 

urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('about/', views.about, name='about'),
    path('notes/', views.note_index, name='note-index'),
    path('notes/<int:note_id>/', views.note_detail, name='note-detail'),
    path('notes/create/', views.NoteCreate.as_view(), name='note-create'),
    path('notes/<int:pk>/update/', views.NoteUpdate.as_view(), name='note-update'),
    path('notes/<int:pk>/delete/', views.NoteDelete.as_view(), name='note-delete'),
    path('notes/<int:note_id>/checklist/', views.checklist_view, name='checklist'),
    path('toggle-task/<int:item_id>/', views.toggle_task, name='toggle-task'),
    path('notes/<int:note_id>/add-reaction/<int:reaction_id>/', views.add_reaction, name='add-reaction'),
    path('notes/<int:note_id>/remove-reaction/<int:reaction_id>/', views.remove_reaction, name='remove-reaction'),
    path('delete_task/<int:item_id>/', views.delete_task, name='delete-task'),
    path('notes/<int:note_id>/complete-all/', views.complete_all_tasks, name='complete-all'),
    path('notes/<int:note_id>/delete-all/', views.delete_all_tasks, name='delete-all'),
    path('update-task/<int:item_id>/', views.update_task, name='update-task'),
    path('notes/<int:note_id>/toggle-pin/', views.toggle_pin, name='toggle-pin'),
    path('accounts/signup/', views.signup, name='signup'),
]