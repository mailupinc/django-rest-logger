import logging

from django.conf import settings

settings.API_LOGGER_ENABLED = getattr(settings, "API_LOGGER_ENABLED", True)

settings.API_LOGGER_URL_PATH_TO_EXCLUDE = getattr(settings, "API_LOGGER_URL_PATH_TO_EXCLUDE", ())

settings.API_LOGGER_HASH_RESPONSE_DATA = getattr(settings, "API_LOGGER_HASH_RESPONSE_DATA", True)

settings.API_LOGGER_HASH_RESPONSE_ERRORS = getattr(settings, "API_LOGGER_HASH_RESPONSE_ERRORS", True)

settings.API_LOGGER_KEY_PATH_TO_HASH = getattr(settings, "API_LOGGER_KEY_PATH_TO_HASH", ())

if settings.API_LOGGER_HASH_RESPONSE_DATA:
    settings.API_LOGGER_KEY_PATH_TO_HASH += (("response", "data"),)

settings.API_LOGGER_SENSITIVE_KEYS = getattr(settings, "API_LOGGER_SENSITIVE_KEYS", ())

# Common secret-bearing key names, matched as case-insensitive substrings
settings.API_LOGGER_SENSITIVE_KEYS += (
    "password",
    "passwd",
    "secret",
    "token",
    "api_key",
    "apikey",
    "access_key",
    "private_key",
)

# Masked only when the key name is exactly one of these (API_LOGGER_SENSITIVE_KEYS matches substrings)
settings.API_LOGGER_SENSITIVE_EXACT_KEYS = getattr(settings, "API_LOGGER_SENSITIVE_EXACT_KEYS", ())

# Never masked when the key name is exactly one of these, even if it contains a sensitive key
settings.API_LOGGER_NOT_SENSITIVE_KEYS = getattr(settings, "API_LOGGER_NOT_SENSITIVE_KEYS", ())

settings.API_LOGGER_NOT_SENSITIVE_KEYS += ("token_type",)

# Request headers whose value is masked in the log (case-insensitive names)
# Headers whose name matches a sensitive key (e.g. X-Api-Key, X-Auth-Token) are masked too
settings.API_LOGGER_SENSITIVE_HEADERS = getattr(settings, "API_LOGGER_SENSITIVE_HEADERS", ())

settings.API_LOGGER_SENSITIVE_HEADERS += ("Authorization", "Proxy-Authorization", "Cookie", "Set-Cookie")

settings.API_LOGGER_DEFAULT_LOG_LEVEL = getattr(settings, "API_LOGGER_DEFAULT_LOG_LEVEL", logging.INFO)

settings.API_LOGGER_APP_NAME = getattr(settings, "API_LOGGER_APP_NAME", "")
