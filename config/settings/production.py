import os
from .base import *

DEBUG = os.environ.get('DEBUG') == 'True'
SECRET_KEY = os.environ.get('SECRET_KEY')
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS').split(",")


DATABASES = {
    "default": {
        "ENGINE": os.environ.get('DB_ENGINE'),
        "HOST": os.environ.get("DB_HOST"),
        "NAME": os.environ.get("DB_NAME"),
        "USER": os.environ.get("DB_USER"),
        "PASSWORD": os.environ.get("DB_PASS"),
        "PORT": os.environ.get("DB_PORT", "5432"),
        "OPTIONS": {
            "sslmode": os.environ.get("SSL_MODE"),
            "channel_binding": os.environ.get("CHANNEL_BINDING")

        },
    }
}

SECURE_SSL_REDIRECT = os.environ.get("SECURE_SSL_REDIRECT") == "True"
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')


SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE") == "True"
CSRF_COOKIE_SECURE = os.environ.get("CSRF_COOKIE_SECURE") == "True"

SECURE_HSTS_SECONDS = int(os.environ.get("SECURE_HSTS_SECONDS"))
SECURE_HSTS_INCLUDE_SUBDOMAINS = os.environ.get(
    "SECURE_HSTS_INCLUDE_SUBDOMAINS") == "True"
SECURE_HSTS_PRELOAD = os.environ.get("SECURE_HSTS_PRELOAD") == "True"
SECURE_CONTENT_TYPE_NOSNIFF = os.environ.get(
    "SECURE_CONTENT_TYPE_NOSNIFF") == "True"
X_FRAME_OPTIONS = os.environ.get("X_FRAME_OPTIONS")

MAILERS = {
    'default': {
        'BACKEND': os.environ.get("DB_MAILERS_BACKEND"),
    },
}


REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        os.environ.get("AUTHENTICATION_CLASS"),
    ],

    'EXCEPTION_HANDLER': os.environ.get("EXCEPTION_HANDLER"),
    "DEFAULT_SCHEMA_CLASS": os.environ.get("DEFAULT_SCHEMA_CLASS"),

    "DEFAULT_FILTER_BACKENDS": os.environ.get("DEFAULT_FILTER_BACKENDS").split(",")

}

SPECTACULAR_SETTINGS = {
    "TITLE": os.environ.get("TITLE"),
    "DESCRIPTION": os.environ.get("DESCRIPTION"),
    "VERSION": os.environ.get("VERSION"),

    "SWAGGER_UI_DIST": os.environ.get("SWAGGER_UI_DIST"),
    "SWAGGER_UI_FAVICON_HREF": os.environ.get("SWAGGER_UI_FAVICON_HREF"),
    "REDOC_DIST": os.environ.get("REDOC_DIST"),
    "COMPONENT_SPLIT_REQUEST": os.environ.get("COMPONENT_SPLIT_REQUEST")
}


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(seconds=int(os.environ.get("ACCESS_TOKEN_LIFETIME"))),
    "REFRESH_TOKEN_LIFETIME": timedelta(seconds=int(os.environ.get("REFRESH_TOKEN_LIFETIME"))),

    "ROTATE_REFRESH_TOKENS": os.environ.get("ROTATE_REFRESH_TOKENS"),
    "BLACKLIST_AFTER_ROTATION": os.environ.get("BLACKLIST_AFTER_ROTATION")
}
