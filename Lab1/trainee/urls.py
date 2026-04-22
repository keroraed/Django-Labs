from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('<int:pk>/', views.trainee_detail, name='trainee_detail'),
    path('create/', views.TraineeCreateView.as_view(), name='trainee_create'),
    path('<int:pk>/update/', views.TraineeUpdateView.as_view(), name='trainee_update'),
    path('<int:pk>/delete/', views.trainee_delete, name='trainee_delete'),
]
