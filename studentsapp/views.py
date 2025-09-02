from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import logout as auth_logout
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.db.models import Q

from .models import Student, Parent
from .forms import StudentForm, ParentForm

# -------------------------
# Logout View
# -------------------------
def logout_view(request):
    """
    Logs out the user, clears session data, and redirects to login page.
    """
    auth_logout(request)  # Invalidate the session and clear all session data
    response = redirect('login')
    # Add headers to prevent browser from caching login page with credentials
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

# -------------------------
# Student Views
# -------------------------
class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 20
    login_url = 'login'

class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'
    login_url = 'login'

class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    login_url = 'login'

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('student_detail', kwargs={'pk': self.object.pk})

class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    login_url = 'login'

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('student_detail', kwargs={'pk': self.object.pk})

class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
    login_url = 'login'

def student_search(request):
    query = request.GET.get('q', '')
    students = Student.objects.filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query) |
        Q(current_class__icontains=query) |
        Q(stream__icontains=query)
    )
    html = render_to_string('students/student_list_results.html', {'students': students})
    return JsonResponse({'html': html})

# -------------------------
# Parent Views
# -------------------------
class ParentListView(LoginRequiredMixin, ListView):
    model = Parent
    template_name = 'students/parent_list.html'
    context_object_name = 'parents'
    paginate_by = 20
    login_url = 'login'

class ParentDetailView(LoginRequiredMixin, DetailView):
    model = Parent
    template_name = 'students/parent_detail.html'
    context_object_name = 'parent'
    login_url = 'login'

class ParentCreateView(LoginRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'students/parent_form.html'
    login_url = 'login'

    def get_success_url(self):
        return reverse('parent_list')

class ParentUpdateView(LoginRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'students/parent_form.html'
    login_url = 'login'

    def get_success_url(self):
        return reverse('parent_detail', kwargs={'pk': self.object.pk})

class ParentDeleteView(LoginRequiredMixin, DeleteView):
    model = Parent
    template_name = 'students/parent_confirm_delete.html'
    success_url = reverse_lazy('parent_list')
    login_url = 'login'

def parent_search(request):
    query = request.GET.get('q', '')
    parents = Parent.objects.filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query) |
        Q(city__icontains=query) |
        Q(state__icontains=query) |
        Q(parent_type__icontains=query)
    )
    html = render_to_string('students/parent_list_results.html', {'parents': parents})
    return JsonResponse({'html': html})
