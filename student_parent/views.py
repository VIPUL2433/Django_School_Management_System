from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.template import loader
from django.views.decorators.csrf import csrf_exempt
from .forms import formDataToTableColMap, formParaentDataToTableCoMap
from .models import Student, Parent

def student_list(request):
    students_list= Student.objects.values_list('firstname','lastname','roll_no','profile_photo')
    profile_photo = Student.objects.filter()
    template = loader.get_template('students_list.html')
    context = {
        'student_list': students_list,
        'profile_photo':profile_photo,
    }
    return HttpResponse(template.render(context, request))
    
def student(request):
    return render(request,'student_registration.html')
@csrf_exempt
def submitform1(request):
    #return HttpResponse(response.POST)
    template = loader.get_template('parent_registration.html')
    if request.method == 'POST':
        form = formDataToTableColMap(request.POST, request.FILES)
        #return HttpResponse(form)
        if form.is_valid():
            form.save()
            return HttpResponse(template.render())
        else:
            return HttpResponse("data not filled correctlly!")
@csrf_exempt       
def submitform2(response):  
    if response.method == 'POST':
        forms = formParaentDataToTableCoMap(response.POST)
        if forms.is_valid():
            forms.save()
            return render(response,'student_success.html')
        else:
            return HttpResponse("data not filled correctlly!")      

def studentDetail(request, roll_no):
    sdetails = Student.objects.filter(roll_no=roll_no)
    template = loader.get_template('student_full_detail.html')
    context = {
        'sdetails':sdetails
    }
    return HttpResponse(template.render(context,request))

def parentDetail(request, id):
    pdetails = Parent.objects.filter(id=id)
    template = loader.get_template('parent_full_detail.html')
    context = {
        'pdetails':pdetails
    }
    return HttpResponse(template.render(context,request))