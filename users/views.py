from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import update_session_auth_hash, authenticate, login, logout
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model

from .forms import RegisterForm, LoginForm
from users.models import StudentQuery
from users.forms import StudentQueryForm
from users.utils import generate_ai_response 

import random
import json



@csrf_exempt
def resend_otp_view(request):
    if request.method == 'POST':
        registration_data = request.session.get('registration_data')
        if not registration_data:
            return JsonResponse({'error': 'Session expired. Please register again.'}, status=400)
        # Generate new OTP
        otp = str(random.randint(100000, 999999))
        registration_data['otp'] = otp
        request.session['registration_data'] = registration_data
        username = registration_data['username']
        email = registration_data['email']
        html_message = f'''
        <div style="max-width:480px;margin:0 auto;background:#f4f6f9;border-radius:10px;box-shadow:0 2px 8px #0001;font-family:sans-serif;">
          <div style="background:#007bff;padding:18px 0 12px 0;border-radius:10px 10px 0 0;text-align:center;">
            <img src="https://drive.google.com/thumbnail?id=1SNxofk7dFnT2OaMuHWdqNFc1GPF_0fLx&sz=w2000" alt="Code Nest" style="height:48px;margin-bottom:8px;">
            <h2 style="color:#fff;margin:0;font-weight:600;letter-spacing:1px;">Code Nest</h2>
          </div>
          <div style="padding:32px 24px 24px 24px;">
            <h3 style="color:#007bff;margin-top:0;margin-bottom:16px;font-weight:600;">Verify Your Email</h3>
            <p style="color:#333;font-size:16px;">Hi <b>{username}</b>,</p>
            <p style="color:#333;font-size:15px;">Thank you for registering on <b>Code Nest</b>!<br>Your One-Time Password (OTP) for email verification is:</p>
            <div style="text-align:center;margin:24px 0;">
              <span style="display:inline-block;background:#e9ecef;color:#007bff;font-size:2rem;font-weight:700;letter-spacing:6px;padding:16px 32px;border-radius:8px;border:2px dashed #007bff;">{otp}</span>
            </div>
            <p style="color:#555;font-size:15px;">Enter this 6-digit OTP on the registration page to complete your sign up.<br><b>This OTP is valid for a short time only.</b></p>
            <hr style="margin:24px 0;">
            <p style="color:#888;font-size:13px;text-align:center;">If you did not request this, you can safely ignore this email.<br>Need help? Contact <a href="mailto:harshpandeylucifer@gmail.com" style="color:#007bff;">harshpandeylucifer@gmail.com</a></p>
            <div style="text-align:center;margin-top:18px;">
              <a href="https://lucifer01430.github.io/Portfolio/" style="color:#007bff;text-decoration:none;font-weight:600;">&copy; 2025 Code Nest</a>
            </div>
          </div>
        </div>
        '''
        send_mail(
            subject='Code Nest - Verify your email',
            message=f'Hi {username},\n\nYour OTP for registration is: {otp}\n\nUse this to verify your email and complete your registration.\n\n- Code Nest',
            from_email='noreply@codenest.com',
            recipient_list=[email],
            fail_silently=False,
            html_message=html_message
        )
        return JsonResponse({'success': True})
    return JsonResponse({'error': 'Invalid request'}, status=400)





def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # Check for existing user with same username or email
            if User.objects.filter(username=username).exists() or User.objects.filter(email=email).exists():
                messages.error(request, "A user with this username or email already exists. Please login or use a different email.")
                return redirect('register_error')

            # Generate 6-digit OTP
            otp = str(random.randint(100000, 999999))
            request.session['registration_data'] = {
                'username': username,
                'email': email,
                'password': password,
                'otp': otp,
            }

            # Send OTP via email (HTML styled)
            html_message = f'''
            <div style="max-width:480px;margin:0 auto;background:#f4f6f9;border-radius:10px;box-shadow:0 2px 8px #0001;font-family:sans-serif;">
              <div style="background:#007bff;padding:18px 0 12px 0;border-radius:10px 10px 0 0;text-align:center;">
                <img src="https://drive.google.com/thumbnail?id=1SNxofk7dFnT2OaMuHWdqNFc1GPF_0fLx&sz=w2000
" alt="Code Nest" style="height:48px;margin-bottom:8px;">
                <h2 style="color:#fff;margin:0;font-weight:600;letter-spacing:1px;">Code Nest</h2>
              </div>
              <div style="padding:32px 24px 24px 24px;">
                <h3 style="color:#007bff;margin-top:0;margin-bottom:16px;font-weight:600;">Verify Your Email</h3>
                <p style="color:#333;font-size:16px;">Hi <b>{username}</b>,</p>
                <p style="color:#333;font-size:15px;">Thank you for registering on <b>Code Nest</b>!<br>Your One-Time Password (OTP) for email verification is:</p>
                <div style="text-align:center;margin:24px 0;">
                  <span style="display:inline-block;background:#e9ecef;color:#007bff;font-size:2rem;font-weight:700;letter-spacing:6px;padding:16px 32px;border-radius:8px;border:2px dashed #007bff;">{otp}</span>
                </div>
                <p style="color:#555;font-size:15px;">Enter this 6-digit OTP on the registration page to complete your sign up.<br><b>This OTP is valid for a short time only.</b></p>
                <hr style="margin:24px 0;">
                <p style="color:#888;font-size:13px;text-align:center;">If you did not request this, you can safely ignore this email.<br>Need help? Contact <a href="mailto:harshpandeylucifer@gmail.com" style="color:#007bff;">harshpandeylucifer@gmail.com</a></p>
                <div style="text-align:center;margin-top:18px;">
                  <a href="https://lucifer01430.github.io/Portfolio/" style="color:#007bff;text-decoration:none;font-weight:600;">&copy; 2025 Code Nest</a>
                </div>
              </div>
            </div>
            '''
            send_mail(
                subject='Code Nest - Verify your email',
                message=f'Hi {username},\n\nYour OTP for registration is: {otp}\n\nUse this to verify your email and complete your registration.\n\n- Code Nest',
                from_email='noreply@codenest.com',
                recipient_list=[email],
                fail_silently=False,
                html_message=html_message
            )

            return redirect('verify_otp')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')  # already logged in

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.userprofile.full_name}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')


def verify_otp_view(request):
    registration_data = request.session.get('registration_data')

    if not registration_data:
        messages.error(request, "Session expired. Please register again.")
        return redirect('register')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        if entered_otp == registration_data['otp']:
            # Create the user
            user = User.objects.create_user(
                username=registration_data['username'],
                email=registration_data['email'],
                password=registration_data['password']
            )
            messages.success(request, "Registration successful. Please login.")
            del request.session['registration_data']
            return redirect('login')
        else:
            messages.error(request, "Invalid OTP. Please try again.")

    return render(request, 'users/verify_otp.html')


def register_error_view(request):
    return render(request, 'users/register_error.html')




@login_required
def submit_query(request):
    form = StudentQueryForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        query = form.save(commit=False)
        query.user = request.user

        # ❌ Don't auto-resolve or generate AI response here
        # Just save and keep it pending for admin review
        query.status = "Pending"
        query.save()

        return redirect('submit_query')

    user_queries = StudentQuery.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'users/submit_query.html', {
        'form': form,
        'queries': user_queries
    })
    



@login_required
def query_detail_view(request, pk):
    query = get_object_or_404(StudentQuery, pk=pk, user=request.user)
    return render(request, 'users/query_detail.html', {'query': query})


@login_required
def student_password_change(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # important to keep user logged in
            messages.success(request, 'Password changed successfully!')
            return redirect('student_profile')  
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'users/student_password_change.html', {'form': form})
