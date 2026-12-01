from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('home/', home, name='home'),
    path('profile/', profile_view, name='profile'),
    path('job_post/', job_post, name='job_post'),
    path('my_jobs/', my_jobs, name='my_jobs'),
    path('jobs/', job_list, name='job_list'),
    path('apply/<int:job_id>/', apply, name='apply'),
    path('my-applications/', my_applications, name='my_applications'),
    path('skill-match/', skill_match, name='skill_match'),
]