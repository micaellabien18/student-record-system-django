from django.urls import path
from . import views
from .views import QRCodePageView
from .views import pdf

urlpatterns = [
    path('', views.signin, name='signin'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('students/', views.students, name='students'),
    path('add/', views.add, name='add'),
    path('logout/', views.logout_user, name='logout'),
    path('record/<int:pk>', views.student_record, name='record'),
    path('update/<int:pk>', views.update, name='update'),
    path('delete/<int:pk>', views.delete, name='delete'),
    path('qrcode/<int:student_id>/', QRCodePageView.as_view(), name='qrcode'),
    path('pdf/<int:student_id>/', pdf.as_view(), name='pdf'),
]