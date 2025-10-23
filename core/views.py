# views.py (updated dashboard view for advanced badges)
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from projects.models import StudentProjectSubmission

@login_required
def dashboard(request):
    user = request.user
    submissions = StudentProjectSubmission.objects.filter(student=user)
    approved_subs = submissions.filter(status='Approved')

    # Basic counts
    total_projects = submissions.count()
    approved_count = approved_subs.count()
    pending_count = submissions.filter(status='Pending').count()
    rejected_count = submissions.filter(status='Rejected').count()

    # Skills: distinct difficulty levels of approved projects
    skills = approved_subs.values_list('project__difficulty', flat=True).distinct().count()
    achievements = approved_count

    # Badge Logic
    badges = []
    if approved_count >= 1:
        badges.append("First Project Completed")
    if approved_count >= 5:
        badges.append("5 Projects Completed")

    hard_count = approved_subs.filter(project__difficulty="Hard").count()
    if hard_count >= 3:
        badges.append("3 Hard Projects Mastered")

    difficulties = approved_subs.values_list('project__difficulty', flat=True).distinct()
    if set(['Easy', 'Medium', 'Hard']).issubset(set(difficulties)):
        badges.append("All Skill Levels Mastered")

    context = {
        'total_projects': total_projects,
        'approved_count': approved_count,
        'pending_count': pending_count,
        'rejected_count': rejected_count,
        'skills': skills,
        'achievements': achievements,
        'badges': badges,
    }
    return render(request, 'core/dashboard.html', context)
