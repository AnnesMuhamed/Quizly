from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken


def set_auth_cookie(response, key, value):
    """Stores a token in an HttpOnly cookie."""
    response.set_cookie(
        key=key,
        value=value,
        httponly=True,
        secure=True,
        samesite='Lax'
    )


def get_user_data(user):
    """Returns the public data of a user."""
    return {
        'id': user.id,
        'username': user.username,
        'email': user.email
    }


def blacklist_refresh_token(refresh_token):
    """Blocks a refresh token so it cannot be used again."""
    if refresh_token is None:
        return
    try:
        RefreshToken(refresh_token).blacklist()
    except TokenError:
        return
