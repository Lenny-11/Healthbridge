from django.shortcuts import render,redirect,get_object_or_404

from myapp.models import Myappointment


# Create your views/functions here.

def home (request):
        return render(request, 'index.html')
def start (request):
        return render(request, 'starter-page.html')
def about (request):
        return render(request, 'about.html')
def appointment (request):
        if request.method == 'POST':
            all = Myappointment(
                name = request.POST['name'],
                email = request.POST['email'],
                phone = request.POST['phone'],
                date = request.POST['date'],
                department = request.POST['department'],
                doctor = request.POST['doctor'],
                message = request.POST['message'],

            )
            all.save()
            return render(request, 'appointment.html')
        else:
            return redirect('/appointment/')

def show (request):
    allappointments = Myappointment.objects.all()
    return render (request,'show.html',{'allappointments':allappointments})




def edit(request, id):
    editappointment = get_object_or_404(Myappointment, id=id)
    if request.method=='POST':
        editappointment.name=request.POST.get('name')
        editappointment.name=request.POST.get('email')
        editappointment.name=request.POST.get('phone')
        editappointment.name=request.POST.get('date')
        editappointment.name=request.POST.get('department')
        editappointment.name=request.POST.get('message')
        editappointment.save()
        return redirect('/show')

    else:
        return render(request, 'edit.html', {'editappointment': editappointment})

def delete(request, id):
    deleteappointment = Myappointment.objects.get(id=id)
    deleteappointment.delete()
    return render(request,'show.html')
    return redirect('/show')