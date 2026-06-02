from django.urls import path
from .views import home, profile, contact,portfolio,grade,student_form

urlpatterns = [

    path('home/',home),
    path('profile/',profile),
    path('contact/',contact),
    path('portfolio/', portfolio),
    path('grade/<int:marks>/', grade),
    path('form', student_form),

]






