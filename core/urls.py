from django.urls import path
from .views import (
    job_list,
    home,
    user_list,
    application_list,
    UserTestAPIView,
)

urlpatterns = [
    path('', home),
    path('jobs/', job_list),
    path('users/', user_list),
    path('applications/', application_list),
    path('user-test/', UserTestAPIView.as_view()),  
]