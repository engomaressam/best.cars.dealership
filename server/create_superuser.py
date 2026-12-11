import os
import sys

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoproj.settings')
django.setup()

# django.setup() must run before this import
from django.contrib.auth import get_user_model  # noqa: E402

# The same variables Django's own `createsuperuser --noinput` reads.
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@bestcars.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

User = get_user_model()

if User.objects.filter(username=username).exists():
    print(f"Superuser '{username}' already exists")
elif not password:
    sys.exit("Set DJANGO_SUPERUSER_PASSWORD (and optionally "
             "DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL) first")
else:
    User.objects.create_superuser(username, email, password)
    print(f"Superuser '{username}' created")
