from .base import *
import os
import dj_database_url
from django.core.exceptions import ImproperlyConfigured

# Override DEBUG and ALLOWED_HOSTS for production
DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')
ALLOWED_HOSTS = [host.strip() for host in ALLOWED_HOSTS if host.strip()]

# Static files configuration (confirm override if needed)
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

cloud_name = CLOUDINARY_STORAGE.get('CLOUD_NAME')
api_key = CLOUDINARY_STORAGE.get('API_KEY')
api_secret = CLOUDINARY_STORAGE.get('API_SECRET')

# Now, use these *variables* in the check
if not all([cloud_name, api_key, api_secret]):
    raise ImproperlyConfigured("Cloudinary credentials (CLOUD_NAME, API_KEY, API_SECRET) must be set in environment variables for production.")

# Database configuration
DATABASES = {
    'default': {}
}

raw_database_url = os.environ.get('DATABASE_URL')
if raw_database_url:
    if isinstance(raw_database_url, bytes):
        database_url_str = raw_database_url.decode('utf-8')
    else:
        database_url_str = raw_database_url
    DATABASES['default'] = dj_database_url.parse(database_url_str, conn_max_age=600)
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Security settings
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True