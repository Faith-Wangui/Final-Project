from django.urls import path
from clinic import views

urlpatterns = [
    path('', views.home, name='my_home'),
    path('about/', views.about, name='my_about'),
    path('appointment/', views.appointment, name='my_appointment'),
    path('service/', views.service, name='my_service'),
    path('doctor/', views.doctor, name='my_doctor'),
    path('doctor/', views.doctor, name='my_doctor-single'),
    path('documentation/', views.documentation, name='my_documentation'),
    path('confirmation/', views.confirmation, name='confirmation'),
    path('department/', views.department, name='my_department'),
    path('department/', views.department, name='my_department-single'),
    path('contact/', views.contact, name='my_contact'),
    path('blog/', views.blog, name='my_blog-single'),
    path('blog/', views.blog, name='my_blog-sidebar'),

    # Patient CRUD
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/create/', views.patient_create, name='patient_create'),
    path('patients/update/<int:pk>/', views.patient_update, name='patient_update'),
    path('patients/delete/<int:pk>/', views.patient_delete, name='patient_delete'),

    # Doctor CRUD
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/create/', views.doctor_create, name='doctor_create'),
    path('doctors/update/<int:pk>/', views.doctor_update, name='doctor_update'),
    path('doctors/delete/<int:pk>/', views.doctor_delete, name='doctor_delete'),

    # Appointment CRUD
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/update/<int:pk>/', views.appointment_update, name='appointment_update'),
    path('appointments/delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),
]




