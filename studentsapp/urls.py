from django.urls import path
from . import views
from .views import (
    StudentListView,
    StudentDetailView,
    StudentCreateView,
    StudentUpdateView,
    StudentDeleteView,
    ParentDeleteView,
)
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Authentication
    path('', auth_views.LoginView.as_view(template_name='students/login.html'), name='login'),  # 👈 root opens login
    path('logout/', views.logout_view, name='logout'),  # 👈 use custom logout view

    # Student URLs
    path('students/', StudentListView.as_view(), name='student_list'),
    path('student/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('student/new/', StudentCreateView.as_view(), name='student_create'),
    path('student/<int:pk>/edit/', StudentUpdateView.as_view(), name='student_update'),
    path('student/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),

    # Parent URLs
    path('parents/', views.ParentListView.as_view(), name='parent_list'),
    path('parent/<int:pk>/', views.ParentDetailView.as_view(), name='parent_detail'),
    path('parent/new/', views.ParentCreateView.as_view(), name='parent_create'),
    path('parent/<int:pk>/edit/', views.ParentUpdateView.as_view(), name='parent_update'),
    path('parent/<int:pk>/delete/', ParentDeleteView.as_view(), name='parent_delete'),

    # Live search
    path('student/search/', views.student_search, name='student_search'),
    path('parents/search/', views.parent_search, name='parent_search'),
]
