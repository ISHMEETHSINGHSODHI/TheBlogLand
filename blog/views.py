from django.shortcuts import render,HttpResponseRedirect
# from django.contrib.auth.forms import UserCreationForm
#default form given by django for user creation
from .forms import SignUpForm,LoginForm,PostForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from .models import Post
from django.contrib.auth.models import Group
# Create your views here.
# Home page rendering
#I@12345678
#superuser:admin1
#password:12345678


def home(request):
    posts=Post.objects.all()
    return render(request,'blog/home.html',{'posts':posts})

def about(request):
    return render(request,'blog/about.html')

def contact(request):
    return render(request,'blog/contact.html')

def dashboard(request):
    # if the user is logged in then only he can view the dashboard else the dashboard will not be visible to the user
    if request.user.is_authenticated:
        posts=Post.objects.all()
        user=request.user
        full_name=user.get_full_name()
        gps=user.groups.all()
        return render(request,'blog/dashboard.html',{'posts':posts,'full_name':full_name,'groups':gps})
    else:
        return HttpResponseRedirect('/login/')

def user_logout(request):
    logout(request)
    return HttpResponseRedirect('home')

def user_signup(request):
    if request.method=='POST':
        form=SignUpForm(request.POST)
        if form.is_valid():
            messages.success(request,'Congratulation!! You have become author')
            user=form.save()
            group=Group.objects.get(name='Author')
            user.groups.add(group)
    else:
        form=SignUpForm()
    form=SignUpForm()
    return render(request,'blog/signup.html',{'form':form})

# def user_login(request):
#     if not request.user.is_authenticated:
# # if user is not authenticated then it will be redirected to login and then to dashboard else the user will directly be redirected to dashboard
#         if request.method=="POST":
#             form=LoginForm(request=request,data=request.POST)
#             if form.is_valid():
#                 uname=form.cleaned_data['username']
#                 upass=form.cleaned_data['password']
#                 user=authenticate(username=uname,password=upass)
#                 if user is not None:
#                     login(request,user)
#                     messages.success(request,'Logged In Successfully')
#                     return HttpResponseRedirect('/dashboard/')
#             else:
#                 form=LoginForm()
#             return render(request,'blog/login.html',{'form':form})
#     else:
#         return HttpResponseRedirect('/dashboard/')

def user_login(request):
    # If the user is already authenticated, redirect to the dashboard
    if request.user.is_authenticated:
        return HttpResponseRedirect('/dashboard')

    # If the user is not authenticated
    if request.method == "POST":
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            uname = form.cleaned_data['username']
            upass = form.cleaned_data['password']
            user = authenticate(username=uname, password=upass)
            if user is not None:
                login(request, user)
                messages.success(request, 'Logged In Successfully')
                return HttpResponseRedirect('/dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    else:
        form = LoginForm()

    # Default return: Render the login page with the form
    return render(request, 'blog/login.html', {'form': form})
# add new post
def add_post(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            form=PostForm(request.POST)
            if form.is_valid():
                title=form.cleaned_data['title']
                desc=form.cleaned_data['desc']
                pst=Post(title=title,desc=desc)
                pst.save()
                form=PostForm()
                return HttpResponseRedirect('/dashboard/')
        else:
            form=PostForm()
        return render(request,'blog/addpost.html',{'form':form})
    else:
        return HttpResponseRedirect('/login/')
    
#update post
def update_post(request,id):
    if request.user.is_authenticated:
        if request.method=="POST":
            pi=Post.objects.get(pk=id)
            form=PostForm(request.POST,instance=pi)
            if form.is_valid():
                form.save()
        else:
            pi=Post.objects.get(pk=id)
            form=PostForm(instance=pi)
        return render(request,'blog/updatepost.html',{'form':form})
        # return HttpResponseRedirect('/dashboard/')
    else:
        return HttpResponseRedirect('/login/')
#delete post
def delete_post(request,id):
    if request.user.is_authenticated:
             if request.method=="POST":
                pi=Post.objects.get(pk=id)
                pi.delete()
                return HttpResponseRedirect('/dashboard/')
    else:
        return HttpResponseRedirect('/login/')