from django.urls import path
from . import views

urlpatterns = [
    path('student_parent/', views.student_list, name='Student'),
    path('student_registration/',views.student, name='student_registation'),
    path('submitform_student/', views.submitform1, name='submitform1'),
    path('submitform_parent/', views.submitform2, name='submitform2'),
    path('student_details/<int:roll_no>', views.studentDetail, name='studentDetail'),
    path('parent_details/<int:id>', views.parentDetail, name='parentDetail'),
]