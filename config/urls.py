from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

from users.admin_views import generate_admin_ai

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('users.urls')),
    path('', include('core.urls')),
    path('projects/', include('projects.urls')),
    path('', lambda request: redirect('register')),  

    # ✅ Gemini AI endpoint for Admin
    path('generate-ai/', generate_admin_ai, name='admin_generate_ai'),  # Shortened clean path
]

# Static/media config
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
