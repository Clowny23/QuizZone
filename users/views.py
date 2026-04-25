from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from quiz.models import Score
from django.db.models import Avg, Max

def home(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    return render(request, 'users/home.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! Please login.')
            return redirect('users:login')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('users:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('users:login')

@login_required(login_url='users:login')
def dashboard(request):
    user_scores = Score.objects.filter(user=request.user)
    total_quizzes = user_scores.count()
    best_score = user_scores.aggregate(Max('score'))['score__max'] or 0
    avg_score = round(user_scores.aggregate(Avg('score'))['score__avg'] or 0, 1)
    recent_scores = user_scores[:5]

    # Calculate rank
    from django.contrib.auth.models import User
    all_users = User.objects.all()
    user_averages = []
    for u in all_users:
        scores = Score.objects.filter(user=u)
        if scores.exists():
            avg = scores.aggregate(Avg('score'))['score__avg']
            user_averages.append((u.id, avg))
    user_averages.sort(key=lambda x: x[1], reverse=True)
    rank = next((i + 1 for i, (uid, _) in enumerate(user_averages) if uid == request.user.id), '-')

    context = {
        'user': request.user,
        'total_quizzes': total_quizzes,
        'best_score': best_score,
        'avg_score': avg_score,
        'recent_scores': recent_scores,
        'rank': rank,
    }
    return render(request, 'users/dashboard.html', context)