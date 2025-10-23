from django.contrib import admin
from .models import Project, StudentProjectSubmission
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'difficulty', 'is_active')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(StudentProjectSubmission)
class StudentProjectSubmissionAdmin(admin.ModelAdmin):
    list_display = ('student', 'project', 'colored_status', 'submitted_on', 'view_certificate_link')
    list_filter = ('status', 'project')
    search_fields = ('student__email', 'project__title')
    readonly_fields = ('submitted_on', 'certificate_preview')

    fieldsets = (
        (None, {
            'fields': (
                'student',
                'project',
                'github_link',
                'status',
                'review_note',
                'certificate_preview',
                'submitted_on',
            )
        }),
    )

    def save_model(self, request, obj, form, change):
        from django.core.mail import send_mail
        from django.template.loader import render_to_string
        from django.utils.html import strip_tags

        # Only send email if status was changed
        if change:
            old = StudentProjectSubmission.objects.get(pk=obj.pk)
            if old.status != obj.status:
                subject = f"Your Project has been {obj.status} - Code Nest"
                context = {
                    'name': obj.student.userprofile.full_name or obj.student.username,
                    'project_title': obj.project.title,
                    'status': obj.status,
                    'review_note': obj.review_note
                }

                html_message = render_to_string("projects/project_review_notification.html", context)
                plain_message = strip_tags(html_message)

                send_mail(
                    subject,
                    plain_message,
                    'noreply@codenest.com',
                    [obj.student.email],
                    html_message=html_message,
                    fail_silently=True
                )

        super().save_model(request, obj, form, change)

    def view_certificate_link(self, obj):
        if obj.status == "Approved":
            url = reverse('admin_view_certificate', args=[obj.id])
            return format_html('<a href="{}" target="_blank">View</a>', url)
        return "-"
    view_certificate_link.short_description = "Certificate"

    def certificate_preview(self, obj):
        if obj.certificate:
            return mark_safe(f'<a href="{obj.certificate.url}" target="_blank">Download</a>')
        return "Auto-generated (not manually uploaded)"
    certificate_preview.short_description = "Certificate Preview"

    def colored_status(self, obj):
        color = 'green' if obj.status == 'Approved' else 'red' if obj.status == 'Rejected' else 'orange'
        return format_html('<span style="color:{};">{}</span>', color, obj.status)
    colored_status.short_description = "Status"


def save_model(self, request, obj, form, change):
    from django.core.mail import send_mail
    from django.template.loader import render_to_string
    from django.utils.html import strip_tags

    send_email = False
    if change:
        old = StudentProjectSubmission.objects.get(pk=obj.pk)
        if old.status != obj.status:
            send_email = True  # delay until after super()

    super().save_model(request, obj, form, change)

    if send_email:
        subject = f"Your Project has been {obj.status} - Code Nest"
        context = {
            'name': obj.student.userprofile.full_name or obj.student.username,
            'project_title': obj.project.title,
            'status': obj.status,
            'review_note': obj.review_note
        }

        html_message = render_to_string("projects/project_review_notification.html", context)
        plain_message = strip_tags(html_message)

        send_mail(
            subject,
            plain_message,
            'noreply@codenest.com',
            [obj.student.email],
            html_message=html_message,
            fail_silently=True
        )
