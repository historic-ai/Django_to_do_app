from django.urls import path
from . import views
urlpatterns=[
    path('addtask/',views.addTask,name='addTask'),
    path('mark_done/<int:pk>/',views.mark_done,name='mark_done'),
     path('mark_undone/<int:pk>/',views.mark_undone,name='mark_undone'),
     path('edit/<int:pk>/',views.edit,name='edit'),
     path('delete/<int:pk>/',views.delete,name='delete'),


]