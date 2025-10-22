from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.CategoryAPIView.as_view(), name='category-list'),
    path('categories/<int:pk>/', views.CategoryDetailAPIView.as_view(), name='category-detail'),
    path('tasks/', views.TaskAPIView.as_view(), name='task-list'),
    path('tasks/<int:pk>/', views.TaskDetailAPIView.as_view(), name='task-detail'),
    path('notes/', views.NoteAPIView.as_view(), name='note-list'),
    path('notes/<int:pk>/', views.NoteDetailAPIView.as_view(), name='note-detail'),
    path('payment_details/', views.PaymentDetailsAPIView.as_view(), name='payment-details-list'),
    path('payment_details/<int:pk>/', views.PaymentDetailsDetailAPIView.as_view(), name='payment-details-detail'),
    path('timers/', views.TimerAPIView.as_view(), name='timer-list'),
    path('timers/<int:pk>/', views.TimerDetailAPIView.as_view(), name='timer-detail'),
    path('configuration/', views.ConfigurationAPIView.as_view(), name='configuration'),
    path('export_tasks_csv/', views.ExportTasksCSVView.as_view(), name='export_tasks_csv'),
]