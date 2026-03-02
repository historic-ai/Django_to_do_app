from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task
# Create your views here.
def addTask(request):
    task=request.POST['task']
    Task.objects.create(task=task,)
    return redirect("home")
def mark_done(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect("home")
def mark_undone(request,pk):
     task=get_object_or_404(Task,pk=pk)
     task.is_completed=False
     task.save()
     return redirect('home')
def edit(request,pk):
    get_task=get_object_or_404(Task,pk=pk)
    if request.method=="POST":
        new_task=request.POST['task']
        get_task.task=new_task
        get_task.save()
        return redirect('home')
   
     
    context={
            "get_task":get_task,}
    return render(request,'edit.html',context)
def delete(request,pk):
     get_task=get_object_or_404(Task,pk=pk)
     get_task.delete()
     return redirect('home')


   