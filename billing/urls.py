from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard),
    path('students', views.students),
    path('add-student', views.add_student),
    path('create-bill/<int:id>', views.create_bill),
    path('bill/<int:id>', views.bill_detail),
]