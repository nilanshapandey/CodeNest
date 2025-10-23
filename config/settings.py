import os
from pathlib import Path
from decouple import config, Csv

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent
BASE_URL = config("BASE_URL")

# Security
SECRET_KEY = config("SECRET_KEY")
DEBUG = config("DEBUG", cast=bool)
ALLOWED_HOSTS = config("ALLOWED_HOSTS", cast=Csv())

# Installed apps
INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'widget_tweaks',
    'captcha',

    # Custom apps
    'core',
    'users',
    'projects',
]

# Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

# Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

# Static & Media
STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Default auto field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Email config
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = config("EMAIL_HOST")
EMAIL_PORT = config("EMAIL_PORT", cast=int)
EMAIL_USE_TLS = config("EMAIL_USE_TLS", cast=bool)
EMAIL_USE_SSL = config("EMAIL_USE_SSL", cast=bool)
EMAIL_HOST_USER = config("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = config("EMAIL_HOST_PASSWORD")
EMAIL_ADMIN = config("EMAIL_ADMIN", default='admin@example.com')
EMAIL_VERIFICATION_TOKEN_EXPIRY_TIME = 2  # in hours

# Google reCAPTCHA
RECAPTCHA_PUBLIC_KEY = config("RECAPTCHA_PUBLIC_KEY")
RECAPTCHA_PRIVATE_KEY = config("RECAPTCHA_PRIVATE_KEY")

# Google Gemini AI
GEMINI_API_KEY = config("GEMINI_API_KEY")

# Jazzmin admin panel settings
JAZZMIN_SETTINGS = {
    "site_title": "Code Nest Admin",
    "site_header": "Code Nest",
    "site_brand": "Code Nest",
    "site_logo": "dist/img/AdminLTELogo.png",  # static path to your logo
    "site_logo_classes": "img-circle elevation-3",
    "welcome_sign": "Welcome to Code Nest Admin Panel",
    "copyright": " Harsh Pandey",
    
    "user_avatar": "userprofile.profile_picture",  # assuming profile_picture in UserProfile model

    # Sidebar and navigation
    "show_sidebar": True,
    "navigation_expanded": True,
    "default_icon_parents": "fas fa-code",
    "default_icon_children": "fas fa-dot-circle",


    "topmenu_links": [
        {"name": "Dashboard", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"model": "users.userprofile"},
        {"model": "projects.studentprojectsubmission"},
        {"name": "Code Nest Website", "url": "https://lucifer01430.github.io/Portfolio/", "new_window": True},
    ],

    "usermenu_links": [
        {"name": "Profile", "url": "/projects/profile/", "new_window": False},
        {"name": "Logout", "url": "/auth/logout/", "new_window": False},
    ],

    # UI tweaks
    "show_ui_builder": False,
    "hide_apps": [],
    "hide_models": [],
    "order_with_respect_to": ["users", "projects"],
    "related_modal_active": True,
    
    
    "icons": {
        "auth": "fas fa-users-cog",
        "users": "fas fa-user",
        "users.UserProfile": "fas fa-id-card",
        "users.StudentQuery": "fas fa-question-circle",
        "projects": "fas fa-project-diagram",
        "projects.Project": "fas fa-lightbulb",
        "projects.StudentProjectSubmission": "fas fa-tasks",
        "auth.Group": "fas fa-user-shield",   # Icon for Groups
        "auth.User": "fas fa-user",           # Icon for Users
    },

    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle",

}

# Authentication Settings
LOGIN_URL = '/auth/login/'               
LOGIN_REDIRECT_URL = '/dashboard/'       
LOGOUT_REDIRECT_URL = '/auth/login/'     
