from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from . models import Topic,Room,Message
from .forms import RoomForm


def home(request):
    topics = Topic.objects.all()
    rooms=Room.objects.all()
    context = {
        'name':"navaneeth",
        'topics':topics,
        'rooms':rooms,
    }
    return render(request,'base/home.html',context)


@login_required
def create_room(request):

    if request.method == "POST":
        form= RoomForm(request.POST)

        if form.is_valid():
            room=form.save(commit=False)
            room.host = request.user

            room.save()

            return redirect('home')
    else:
        form=RoomForm()

    context= {
        'form':form
    }


    return render(request,'base/create_room.html',context)



def register_user(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password =request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request,user)

        return redirect('home')

    return render(request,'base/register.html')



def login_view(request):

    if request.method =="POST":
        username= request.POST.get('username')
        password =request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request,user)
            return redirect('home')
        
    return render(request,'base/login.html')


def logout_view(request):
    logout(request)

    return redirect('login')


def room(request,pk):
    room = Room.objects.get(id=pk)

    context = {
        'room' : room
    }

    return render(request,'base/room.html',context)


@login_required
def update_room(request,pk):
    room = get_object_or_404(Room,id=pk)

    if request.user != room.host:
        return redirect('home')

    form = RoomForm(instance=room)

    if request.method == "POST":

        form = RoomForm(request.POST , instance=room)

        if form.is_valid():
            form.save()

            return redirect('room', pk=room.id)

    context = {
        'form':form,
        'room':room,
    }

    return render(request,'base/create_room.html',context)


@login_required
def delete_room(request,pk):
    room = get_object_or_404(Room,id=pk)

    if request.user != room.host:
        return redirect('home')
    

    if request.method == "POST":
        room.delete()
        return redirect('home')

    context = {
        'room':room,
    }

    return render(request,'base/delete_room.html',context)
