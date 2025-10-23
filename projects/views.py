from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Project, StudentProjectSubmission
from .forms import StudentProjectSubmissionForm
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.contrib.admin.views.decorators import staff_member_required
from users.forms import UserUpdateForm, ProfileUpdateForm
from django.db.models import Count
from django.contrib.auth import get_user_model
User = get_user_model()


@login_required
def project_home(request):
    projects = Project.objects.filter(is_active=True).order_by('title')

    submission_dict = {}
    if request.user.is_authenticated and not request.user.is_staff:
        submissions = StudentProjectSubmission.objects.filter(student=request.user)
        submission_dict = {sub.project_id: sub for sub in submissions}

    return render(request, 'projects/project_list.html', {
        'projects': projects,
        'submission_dict': submission_dict
    })


@login_required
def submit_project(request, slug):
    project = get_object_or_404(Project, slug=slug)
    existing = StudentProjectSubmission.objects.filter(student=request.user, project=project).first()

    # Don't allow resubmission unless it's rejected
    if existing and existing.status != "Rejected":
        submitted = True
    else:
        submitted = False

    if request.method == 'POST':
        form = StudentProjectSubmissionForm(request.POST)
        if form.is_valid():
            if existing and existing.status == "Rejected":
                existing.delete()  # allow clean resubmission
            submission = form.save(commit=False)
            submission.student = request.user
            submission.project = project
            submission.save()
            messages.success(request, "Project submitted successfully! Your submission is under review.")
            return redirect('project_home')
    else:
        form = StudentProjectSubmissionForm()

    return render(request, 'projects/submit_project.html', {
        'form': form,
        'project': project,
        'submitted': submitted
    })


@login_required
def view_certificate(request, submission_id):
    submission = get_object_or_404(StudentProjectSubmission, id=submission_id, student=request.user, status="Approved")
    return render(request, 'projects/certificate.html', {'submission': submission})


@staff_member_required
def view_certificate_admin(request, submission_id):
    submission = get_object_or_404(StudentProjectSubmission, id=submission_id)
    return render(request, 'projects/certificate.html', {'submission': submission})

@login_required
def submission_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    try:
        submission = StudentProjectSubmission.objects.get(project=project, student=request.user)
    except StudentProjectSubmission.DoesNotExist:
        raise Http404("You have not submitted this project yet.")

    return render(request, 'projects/submission_detail.html', {
        'submission': submission,
        'project': project,
    })


@login_required
def my_submissions(request):
    submissions = StudentProjectSubmission.objects.filter(student=request.user).select_related('project').order_by('-submitted_on')
    return render(request, 'projects/my_submissions.html', {'submissions': submissions})


@login_required
def my_certificates(request):
    certificates = StudentProjectSubmission.objects.filter(student=request.user, status='Approved')
    return render(request, 'projects/certificate_gallery.html', {'certificates': certificates})



@login_required
def profile_view(request):
    user = request.user
    profile = user.userprofile

    submissions = StudentProjectSubmission.objects.filter(student=user)
    approved_count = submissions.filter(status='Approved').count()
    skills = submissions.filter(status='Approved').values_list('project__difficulty', flat=True).distinct().count()

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('student_profile')  # prevent re-post
    else:
        u_form = UserUpdateForm(instance=user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {
        'user': user,
        'u_form': u_form,
        'p_form': p_form,
        'total_submissions': submissions.count(),
        'approved_count': approved_count,
        'skills': skills,
        'achievements': approved_count,
    }

    return render(request, 'projects/profile.html', context)


@login_required
def progress_report(request):
    user = request.user
    submissions = StudentProjectSubmission.objects.filter(student=user)

    approved = submissions.filter(status='Approved')
    rejected = submissions.filter(status='Rejected')
    pending = submissions.filter(status='Pending')

    difficulty_breakdown = approved.values('project__difficulty').annotate(count=Count('project__difficulty'))

    context = {
        'total': submissions.count(),
        'approved': approved.count(),
        'pending': pending.count(),
        'rejected': rejected.count(),
        'difficulty_breakdown': difficulty_breakdown,
    }
    return render(request, 'projects/progress_report.html', context)

@login_required
def top_coders_view(request):
    from django.db.models import Count, Q, F, Value, CharField, Case, When

    top_students = (
        User.objects.filter(is_staff=False)
        .annotate(
            approved_projects=Count(
                'studentprojectsubmission',
                filter=Q(studentprojectsubmission__status='Approved')
            ),
            badge=Case(
                When(approved_projects__gte=6, then=Value('Gold')),
                When(approved_projects__gte=1, then=Value('Silver')),
                default=Value('Unverified'),
                output_field=CharField()
            )
        )
        .order_by('-approved_projects', 'username')
    )

    return render(request, 'projects/top_coders.html', {
        'top_students': top_students
    })


@login_required
def overview_page(request):
    return render(request, 'projects/overview.html')

