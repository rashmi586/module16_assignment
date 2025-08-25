from django.http import JsonResponse
from django.shortcuts import render,HttpResponseRedirect,redirect, get_object_or_404
from .forms import StudentsRegisteration,ItemForm
from .models import User,Student,Item


# Create your views here.
#login logout signup
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

def add_show(request):
    #stu=Student.object.all()
    #print(stu)
    #adult_students = Student.objects.filter(age__gt=18)
    #for student in adult_students:
        #print(student.name)

    #non_A_students = Student.objects.exclude(grade='A')
    #for student in non_A_students:
      #print(student.name)

    #try:
        #student = Student.objects.get(email='john@example.com')
        #print(student.name)
    #except Student.DoesNotExist:
        #print("Student not found")


    if request.method == 'POST':
        fm=StudentsRegisteration(request.POST)
        
        if fm.is_valid():
            nm=fm.cleaned_data['name']
            em=fm.cleaned_data['email']
            pw=fm.cleaned_data['password']
            reg =User(name=nm,email=em,password=pw)
            reg.save()
            fm=StudentsRegisteration()
            # fm.save()
    else:
        fm=StudentsRegisteration()
        stud=User.objects.all()
    return render(request,'enroll/add_show.html',{'form':fm,'stu':stud})

#this function for delete the data
def delete_data(request, id):
    if request.method == 'POST':
        pi=User.objects.get(pk=id)
        pi.delete()
        return  HttpResponseRedirect('/')
    
#this function will update /edit
def update_data(request,id):
    if request.method == 'POST':
        pi = User.objects.get(pk=id)
        fm=StudentsRegisteration(request.POST,instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        pi = User.objects.get(pk=id)
        fm=StudentsRegisteration(instance=pi)
    return render(request,'enroll/update_students.html',{'form':fm})

    
    #login logout and signup

def signup_view(request):
        if request.method=='POST':
            form=UserCreationForm(request.POST)
            if form.is_valid():
                user=form.save()
                login(request,user)
                return redirect('add_show')
        else:
            form=UserCreationForm()
        return render(request,'enroll/signup.html',{'form':form})

def login_view(request):
        if request.method=='POST':
            form=AuthenticationForm(data=request.POST)
            if form.is_valid():
                user=form.get_user()
                login(request,user)
                return redirect('add_show')
        else:
            form=AuthenticationForm()
        return render(request,'enroll/login.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('add_show')

#javascript_validation
def javascript_validation(request):
    return render(request,'enroll/javascript_validation.html')


#ajax CRUD
def item_list(request):
    items = Item.objects.all()
    return render(request, 'enroll/item_list.html', {'items': items})

def item_create(request):
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            item = form.save()
            return JsonResponse({"id": item.id, "name": item.name, "description": item.description})
    return JsonResponse({"error": "Invalid data"}, status=400)
    
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            item = form.save()
            return JsonResponse({"id": item.id, "name": item.name, "description": item.description})
        return JsonResponse({"message": "Item Edited"})

def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return JsonResponse({"message": "Item deleted"})
