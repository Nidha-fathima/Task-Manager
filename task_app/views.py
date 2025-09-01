from django.shortcuts import render,redirect,get_object_or_404

from .models import Task  

# Create your views here.

def add(request):
    if request.method=='POST':
      name=request.POST.get('name')
      title=request.POST.get('title')
      status=request.POST.get('status')
      password=request.POST.get('password')
     
      task=Task.objects.create(name=name,title=title,status=status,password=password)
      task.save()

      return redirect('view') 
    else:
     task()
    return render(request, 'add.html', {'task': 'its required'})
    

  

def view(request):
   tasks=Task.objects.all()
   return render(request,'view.html',{'tasks':tasks})

def login(request):
   return render(request,'login.html')