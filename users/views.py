from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile, Message
from django.db.models import Q
from django.contrib import messages
from .forms import CustomUserForm, ProfileForm, SkillForm, MessageForm
from .utils import search_profiles , paginator_profiles


def loginPage(request):
    page = 'login'
    
    if request.user.is_authenticated:
        return redirect('profiles')
    
    if request.method == 'POST':
        username = request.POST['username'].lower()
        password = request.POST['password']
        
        try:
            user = User.objects.get(username=username)
        except:
            messages.error(request, "Username does not exist")
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect(request.GET['next'] if 'next' in request.GET else 'account')
        else:
            messages.error(request, "Username or Password Incorrect")
    
    context = {'page': page}
    return render(request, 'users/login_register.html', context)



def registerUser(request):
    page = 'register'
    form = CustomUserForm()
    
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            
            messages.success(request, "Account is created")
            
            login(request, user)
            return redirect('edit-account')
        else:
            messages.error(request, "Error occurred during registration")
    
    context = {'page': page, 'form': form}
    return render(request, 'users/login_register.html', context)


@login_required
def logoutUser(request):
    logout(request)
    messages.info(request, "User logged out")
    return redirect('login')


# Profiles views
@login_required
def profile(request):
    profiles, search_query = search_profiles(request)
    customIndex,profiles = paginator_profiles(request, profiles,3)
    
    context = {'profiles': profiles, "search_query": search_query,'customIndex':customIndex}
    return render(request, 'users/profiles.html', context)

@login_required
def user_profile(request, pk):
    profile = Profile.objects.get(id=pk)
    
    topSkills = profile.skill_set.exclude(description__exact="")
    otherSkills = profile.skill_set.filter(description="")
    
    context = {"profile": profile, "topSkills": topSkills, "otherSkills": otherSkills}
    return render(request, 'users/user-profile.html', context)



@login_required(login_url='login')
def user_account(request):
    profile = request.user.profile
    
    skills = profile.skill_set.all()
    projects = profile.project_set.all()
    
    context = {"profile": profile, 'skills': skills, 'projects': projects}
    return render(request, 'users/account.html', context)


@login_required(login_url='login')
def edit_account(request):
    profile = request.user.profile
    form = ProfileForm(instance=profile)
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)  # Fixed: request.FILES
        if form.is_valid():
            form.save()
            
            return redirect('account')
    
    context = {'form': form}
    return render(request, 'users/profile-form.html', context)

@login_required(login_url='login')
def create_skill(request):
    profile = request.user.profile
    form = SkillForm()
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill =form.save(commit=False)
            skill.owner = profile
            skill.save()
            messages.success(request, "Skill added successfully!")
            return redirect('account')
    context = {'form':form}
    return render(request, 'users/skill_form.html',context)

@login_required(login_url='login')
def update_skill(request,pk):
    profile = request.user.profile
    skill = profile.skill_set.get(id=pk)
    form = SkillForm(instance=skill)
    if request.method == 'POST':
        form = SkillForm(request.POST,instance=skill)
        if form.is_valid():
            skill =form.save(commit=False)
            skill.owner = profile
            skill.save()
            messages.success(request, "Skill update successfully!")
            return redirect('account')
    context = {'form':form}
    return render(request, 'users/skill_form.html',context)


@login_required(login_url='login')
def delete_skill(request,pk):
    profile = request.user.profile
    skill = profile.skill_set.get(id=pk)
    if request.method == 'POST':
        skill.delete()
        messages.success(request, "Skill delete successfully!")
        return redirect('account')
        
    context = {'object':skill}
    return render(request,'delete_template.html',context)


@login_required(login_url='login')
def inbox(request):
    profile = request.user.profile
    messageRequest = profile.messages.all()
    unreadCount = messageRequest.filter(is_read=False).count()
    context = {'messageRequest':messageRequest,'unreadCount':unreadCount}
    return render(request,'users/inbox.html',context)


@login_required(login_url='login')
def messageView(request,pk):
    profile = request.user.profile()
    message = profile.messages.get(id=pk)
    if message.is_read == False:
        message.is_read = True
        message.save()
    context = {'message':message}
    return render(request,'users/message.html',context)


def create_message(request,pk):
    recipient = Profile.objects.get(id=pk)
    form = MessageForm()
    
    try:
        sender = request.user.profile
    except:
        sender = None
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = sender
            message.recipient = recipient
            
            if sender:
                message.name = sender.name
                message.email = sender.email
            message.save()
            messages.success(request, "MSG Sent!")
            return redirect('profile', pk=recipient.id)
    context = {'recipient':recipient,'form':form}
    return render(request,'users/message_form.html',context)