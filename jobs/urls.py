from django.urls import path
from . import views

urlpatterns = [
    path('available-jobs/', views.available_jobs_view, name='available_jobs'),
    path('job/<int:pk>/', views.job_details_view, name='job_details'),
    path('job/<int:pk>/apply/', views.apply_job_view, name='apply_job'),
    path('search/', views.search_view, name='search'),
    path('my-jobs/', views.my_jobs_view, name='my_jobs'),
    path('add-job/', views.add_job_view, name='add_job'),
    path('job/<int:pk>/edit/', views.edit_job_view, name='edit_job'),
    path('job/<int:pk>/delete/', views.delete_job_view, name='delete_job'),
    path('applied-jobs/', views.applied_jobs_view, name='applied_jobs'),
    path('job/<int:pk>/applicants/', views.job_applicants_view, name='job_applicants'),
    path('application/<int:pk>/update-status/', views.update_application_status_view, name='update_application_status'),
    path('application/<int:pk>/remove/', views.remove_application_view, name='remove_application'),
]
