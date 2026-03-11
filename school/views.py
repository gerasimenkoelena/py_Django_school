from django.views.generic import ListView
from django.shortcuts import render

from .models import Student


def students_list(request):
    template = 'school/students_list.html'
    
    # Получаем всех учеников с учителями, сортируем по группе
    students = Student.objects.prefetch_related('teachers').all().order_by('group')
    
    context = {
        'object_list': students,  # Передаем учеников в шаблон
    }

    return render(request, template, context)