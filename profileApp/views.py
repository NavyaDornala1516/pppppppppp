from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from pins.models import Pin, Board
from .models import Profile
from pins.models import SavedPin

from .forms import ProfileForm

@login_required
def my_profile(request):
    return redirect('view_profile', username=request.user.username)

def view_profile(request, username):
    profile = get_object_or_404(Profile, user__username=username)
    saved_pins_list = SavedPin.objects.filter(user=profile.user).select_related('pin')
    
    context = {
        'profile': profile,
        'user_pins': Pin.objects.filter(user=profile.user),
        'saved_pins': [s.pin for s in saved_pins_list],
        'user_boards': Board.objects.filter(user=profile.user),
        'active_tab': 'pins',  
    }
    return render(request, 'profileApp/profile.html', context)

def profile_pins(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)
    context = {
        'profile': profile,
        'user_pins': Pin.objects.filter(user=user),
        'saved_pins': [],
        'user_boards': Board.objects.filter(user=user),
        'active_tab': 'pins',
    }
    return render(request, 'profileApp/profile.html', context)

def profile_saved(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=profile_user)
    saved_pins_list = SavedPin.objects.filter(user=profile_user).select_related('pin')  

    context = {
        'profile': profile,
        'user_pins': [],
        'saved_pins': [s.pin for s in saved_pins_list],
        'user_boards': Board.objects.filter(user=profile_user),
        'active_tab': 'saved',
    }
    return render(request, 'profileApp/profile.html', context)


def profile_boards(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)
    context = {
        'profile': profile,
        'user_pins': [],
        'saved_pins': [],
        'user_boards': Board.objects.filter(user=user),
        'active_tab': 'boards',
    }
    return render(request, 'profileApp/profile.html', context)

@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('view_profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    
    return render(request, 'profileApp/edit_profile.html', {'form': form})

