from django.urls import get_script_prefix


def portal_url(path):
    """Add the active WSGI mount prefix to an internal root-relative URL."""
    if not path or not path.startswith('/') or path.startswith('//'):
        return path

    prefix = get_script_prefix().rstrip('/')
    if not prefix or path == prefix or path.startswith(prefix + '/'):
        return path
    return prefix + path
