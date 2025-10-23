from django.contrib import admin
from django import forms
from django.utils.safestring import mark_safe
from .models import UserProfile, StudentQuery
from .utils import generate_ai_response


# ----------------------------
# User Profile Admin
# ----------------------------
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name']
    search_fields = ['user__username', 'full_name']


# ----------------------------
# Custom Form for StudentQuery with AI styling
# ----------------------------
class StudentQueryAdminForm(forms.ModelForm):
    class Meta:
        model = StudentQuery
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Don't auto-fill admin response
        self.fields['admin_response'].widget.attrs.update({
            'style': 'width: 90%; min-height: 150px;',
        })



# ----------------------------
# Student Query Admin Panel
# ----------------------------
@admin.register(StudentQuery)  # ✅ This was missing!
class StudentQueryAdmin(admin.ModelAdmin):
    form = StudentQueryAdminForm

    list_display = ['user', 'query_type', 'subject', 'status', 'created_at']
    list_filter = ['status', 'query_type', 'created_at']
    search_fields = ['subject', 'message', 'admin_response']
    readonly_fields = ['created_at', 'ai_response_button']

    fieldsets = (
        (None, {
            'fields': (
                'user', 'query_type', 'subject', 'message',
                'ai_response_button',  # 👈 Gemini AI assist button
                'admin_response', 'status', 'created_at',
            )
        }),
    )

    def ai_response_button(self, obj):
        return mark_safe("""
            <button type="button" class="button ai-generate-btn"
                style="margin-bottom:10px; padding:6px 12px; background-color:#007bff; color:white; border:none; border-radius:5px; cursor:pointer;">
                💡 Generate with AI
            </button>
            <p style="font-size:12px;color:#666;">Click to generate a smart reply based on the student's message.</p>
        """)
    ai_response_button.short_description = "Generate AI Response"

    class Media:
        js = ('https://code.jquery.com/jquery-3.6.0.min.js', '/static/js/admin_ai.js')
