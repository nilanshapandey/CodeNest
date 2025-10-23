from django import template
from projects.models import StudentProjectSubmission

register = template.Library()

@register.simple_tag
def get_submission(project, user):
    try:
        return StudentProjectSubmission.objects.get(project=project, student=user)
    except StudentProjectSubmission.DoesNotExist:
        return None
