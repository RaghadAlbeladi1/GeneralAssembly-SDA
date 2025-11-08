from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, permissions
from .serializers import NoteSerializer, ReminderSerializer, PhotoSerializer, UserSerializer, TagSerializer
from .models import Note, Reminder, Photo, Tag
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def create(self, request):
        try:
            serializer = self.serializer_class(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            data = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': UserSerializer(user).data
            }
            return Response(data, status=status.HTTP_201_CREATED)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LoginView(APIView):
    def post(self, request):
        try:
            username = request.data.get("username")
            password = request.data.get("password")
            user = authenticate(username=username, password=password)
            if user:
                tokens = RefreshToken.for_user(user)
                content = {
                    "refresh": str(tokens),
                    "access": str(tokens.access_token),
                    "user": UserSerializer(user).data
                }
                return Response(content, status=status.HTTP_200_OK)
            return Response({"error": "Invalid Credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class VerifyUserView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        try:
            user = User.objects.get(username=request.user.username)
            print("Verify user function in views!!", user)
            try:
                refresh = RefreshToken.for_user(user)
                return Response({
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'user': UserSerializer(user).data
                }, status=status.HTTP_200_OK)
            except Exception as token_error:
                return Response({
                    "detail": "Failed to generate token.",
                    "error": str(token_error)
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as err:
            return Response({
                "detail": "Unexpected error occurred.",
                "error": str(err)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class Home(APIView):
    def get(self, request):
        content = {'message': 'Welcome to Note api home route!'}
        return Response(content)


class NotesIndex(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = NoteSerializer

    def get(self, request):
        try:
            queryset = Note.objects.filter(user=request.user)
            serializer = self.serializer_class(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        print("test")
        try:
            serializer = self.serializer_class(data=request.data)
            if serializer.is_valid():
                serializer.save(user_id=request.user.id)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            print(serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            print( str(err))
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class NoteDetail(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = NoteSerializer

    def get(self, request, note_id):
        try:
            note_queryset = Note.objects.get(id=note_id)
            tags_note_has = Tag.objects.filter(note=note_id)
            tags_note_doesnt_have = Tag.objects.exclude(id__in=note_queryset.tags.all().values_list('id'))
            
            return Response({
                "note": NoteSerializer(note_queryset).data,
                "tagsNoteHas": TagSerializer(tags_note_has, many=True).data,
                "tagsNoteDoesNotHave": TagSerializer(tags_note_doesnt_have, many=True).data,
            }, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def put(self, request, note_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            serializer = self.serializer_class(note, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def delete(self, request, note_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            note.delete()
            return Response({'success': True}, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class RemindersIndex(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ReminderSerializer

    def get(self, request):
        try:
            queryset = Reminder.objects.all()
            serializer = self.serializer_class(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        try:
            serializer = self.serializer_class(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ReminderDetail(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ReminderSerializer

    def get(self, request, reminder_id):
        try:
            queryset = Reminder.objects.get(id=reminder_id)
            reminder = ReminderSerializer(queryset)
            return Response(reminder.data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def put(self, request, reminder_id):
        try:
            reminder = get_object_or_404(Reminder, id=reminder_id)
            serializer = self.serializer_class(reminder, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def delete(self, request, reminder_id):
        try:
            reminder = get_object_or_404(Reminder, id=reminder_id)
            reminder.delete()
            return Response({'success': True}, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SetNotePhoto(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, note_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            url = request.data.get('url')
            title = request.data.get('title', '')
            if not url:
                return Response({'error': 'url is required'}, status=status.HTTP_400_BAD_REQUEST)
            photo, created = Photo.objects.get_or_create(note=note)
            photo.url = url
            photo.title = title
            photo.save()
            serializer = PhotoSerializer(photo)
            return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, note_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            try:
                photo = Photo.objects.get(note=note)
                photo.delete()
                return Response({'success': True}, status=status.HTTP_200_OK)
            except Photo.DoesNotExist:
                return Response({'error': 'No photo for this note'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class TagsIndex(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = TagSerializer

    def get(self, request):
        try:
            queryset = Tag.objects.all()
            serializer = self.serializer_class(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        try:
            serializer = self.serializer_class(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            return Response({"error": str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class TagDetail(APIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = TagSerializer

    def get(self, request, tag_id):
        try:
            tag = get_object_or_404(Tag, id=tag_id)
            return Response(self.serializer_class(tag).data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, tag_id):
        try:
            tag = get_object_or_404(Tag, id=tag_id)
            serializer = self.serializer_class(tag, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, tag_id):
        try:
            tag = get_object_or_404(Tag, id=tag_id)
            tag.delete()
            return Response({'success': True}, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AddTagToNote(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, note_id, tag_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            tag = get_object_or_404(Tag, id=tag_id)
            note.tags.add(tag)
            
            tags_note_has = Tag.objects.filter(note=note_id)
            tags_note_doesnt_have = Tag.objects.exclude(id__in=note.tags.all().values_list('id'))

            return Response({
                "tagsNoteHas": TagSerializer(tags_note_has, many=True).data,
                "tagsNoteDoesNotHave": TagSerializer(tags_note_doesnt_have, many=True).data
            }, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class RemoveTagFromNote(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, note_id, tag_id):
        try:
            note = get_object_or_404(Note, id=note_id)
            tag = get_object_or_404(Tag, id=tag_id)
            note.tags.remove(tag)
            
            tags_note_has = Tag.objects.filter(note=note_id)
            tags_note_doesnt_have = Tag.objects.exclude(id__in=note.tags.all().values_list('id'))

            return Response({
                "tagsNoteHas": TagSerializer(tags_note_has, many=True).data,
                "tagsNoteDoesNotHave": TagSerializer(tags_note_doesnt_have, many=True).data
            }, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({'error': str(err)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)