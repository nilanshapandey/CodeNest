from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
from django.utils.text import slugify



class Project(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)  # <-- ADD THIS
    description = models.TextField()
    difficulty = models.CharField(max_length=50, choices=[("Easy", "Easy"), ("Medium", "Medium"), ("Hard", "Hard")])
    tags = models.CharField(max_length=255, blank=True)
    reference_link = models.URLField(blank=True)
    reference_screenshot = models.ImageField(upload_to="project_refs/", blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class StudentProjectSubmission(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    github_link = models.URLField()
    submitted_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=[("Pending", "Pending"), ("Approved", "Approved"), ("Rejected", "Rejected")], default="Pending")
    review_note = models.TextField(blank=True, null=True)
    certificate = models.FileField(upload_to="certificates/", blank=True, null=True)

    def __str__(self):
        return f"{self.student.email} - {self.project.title}"


