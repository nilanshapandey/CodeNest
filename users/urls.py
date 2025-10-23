from django.urls import path
from . import views
from . import admin_views

urlpatterns = [
    # Auth
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('verify-otp/', views.verify_otp_view, name='verify_otp'),
    path('register-error/', views.register_error_view, name='register_error'),
    path('resend-otp/', views.resend_otp_view, name='resend_otp'),

    # Student Queries
    path('queries/submit/', views.submit_query, name='submit_query'),
    path('queries/<int:pk>/view/', views.query_detail_view, name='query_detail'),
    path('admin/users/generate-ai/', admin_views.generate_admin_ai, name='admin_generate_ai'),

    path('student/change-password/', views.student_password_change, name='student_password_change'),

]
