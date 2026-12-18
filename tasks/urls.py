from django.urls import path
from . import views

app_name = 'tasks' 

urlpatterns = [
    path('', views.todo_list, name='list'),
    path('create/', views.todo_create, name='create'),
    path('<int:pk>/', views.todo_detail, name='detail'),
    path('<int:pk>/update/', views.todo_update, name='update'),
    path('<int:pk>/delete/', views.todo_delete, name='delete'),
]