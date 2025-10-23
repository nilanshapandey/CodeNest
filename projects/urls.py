from django.urls import path
from . import views 

urlpatterns = [
    path('', views.project_home, name='project_home'),
    path('submit/<slug:slug>/', views.submit_project, name='submit_project'),
    path('certificate/<int:submission_id>/', views.view_certificate, name='view_certificate'),
    path('submission/<int:project_id>/', views.submission_detail, name='submission_detail'), 
    path('my-submissions/', views.my_submissions, name='my_submissions'),
    path('admin/certificate/<int:submission_id>/', views.view_certificate_admin, name='admin_view_certificate'),
    path('my-certificates/', views.my_certificates, name='my_certificates'),
    path('profile/', views.profile_view, name='student_profile'),
    path('progress-report/', views.progress_report, name='progress_report'),
    path('top-coders/', views.top_coders_view, name='top_coders'),
    path('overview/', views.overview_page, name='overview'),
   


]   

