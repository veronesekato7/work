from django.contrib import admin
from .models import Student, Parent

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'parent_type', 'city', 'state')
    list_filter = ('parent_type', 'state')
    search_fields = ('last_name', 'first_name', 'email', 'phone')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'age', 'year_of_entry', 'year_in_school', 'current_class')
    list_filter = ('year_in_school', 'year_of_entry', 'current_class')
    search_fields = ('last_name', 'first_name', 'pay_code')
    filter_horizontal = ('guardians',)