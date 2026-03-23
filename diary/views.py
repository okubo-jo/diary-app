from django.shortcuts import render
from .models import Diary

def diary_list(request):
    diaries = Diary.objects.all().order_by('-created_at')
    return render(request, 'diary/list.html', {'diaries': diaries})