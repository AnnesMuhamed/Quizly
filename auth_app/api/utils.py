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
    """Returns the public data of a user"""
    return {
        'id': user.id,
        'username': user.username,
        'email': user.email,
    }
