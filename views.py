from django.shortcuts import render,HttpResponse,redirect
from list.models import todos,d
# Create your views here.
def home(request):
    if(request.method=='POST'):
        text=request.POST.get('text')
        co=todos(text=text)
        co.save()
    context={'v':todos.objects.all()}
    return render(request,'index.html',context)

def de(request):
    if(request.method=='POST'):
        texting=request.POST.get('texting')
        i=todos.objects.filter(text=texting)
        i.delete()
    return redirect('home')

def don(request):
    if(request.method=='POST'):
        n=request.POST.get('n')
        c=d(n=n)
        c.save()
        todos.objects.filter(text=n).delete()
    return redirect('home')

def task(request):
    context={'v':d.objects.all()}
    return render(request,'tasks.html',context)

def e(request):
    if(request.method=='POST'):
        texting=request.POST.get('texting')
        i=d.objects.filter(n=texting)
        i.delete()
    return redirect('tasks')