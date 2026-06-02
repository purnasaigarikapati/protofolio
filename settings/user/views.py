from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,"home.html")

def profile(request):

    return render(request,"profile.html",{"name":"sai","email":"sai@gmail.com",'role':'admin'})
def contact(request):
    return render(request,"contact.html")
def portfolio(request):
    return render(request,"portfolio.html")



def grade(request, marks):

    return render(request, 'marks.html', {
        'marks': marks
    })


# views.py

from django.shortcuts import render
from .models import Student

def student_form(request):

    result = ""

    if request.method == "POST":

        name = request.POST['name']
        email = request.POST['email']

        # Save data into database
        Student.objects.create(
            name=name,
            email=email
        )

        result = "Data Stored Successfully"

    return render(request, 'form.html', {
        'result': result
    })