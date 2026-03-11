from django.contrib import admin

from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'group']  # Показываем имя и класс
    filter_horizontal = ['teachers']  # Для выбора учителей
    list_filter = ['group']  # Фильтр по классам
    search_fields = ['name']  # Поиск по имени


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject']  # Показываем имя и предмет
    list_filter = ['subject']  # Фильтр по предметам
    search_fields = ['name']  # Поиск по имени
    filter_horizontal = ['students']  # Можно редактировать учеников у учителя