from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.exceptions import TokenError

from .serializers import RegistrationSerializer
from .utils import get_user_data, set_auth_cookie


class RegistrationView(APIView):
    """Registers a new user."""

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'detail': 'User created successfully!'},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class HelloWorldView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'message': 'Hello World'})


class CookieTokenObtainPairView(TokenObtainPairView):
    """Logs in a user and stores the tokens in cookies."""

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tokens = serializer.validated_data
        response = Response({
            'detail': 'Login successfully!',
            'user': get_user_data(serializer.user)
        })
        set_auth_cookie(response, 'access_token', tokens['access'])
        set_auth_cookie(response, 'refresh_token', tokens['refresh'])
        return response


class CookieTokenRefreshView(TokenRefreshView):
    """Create a new access token from the refresh token cookie."""

    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get('refresh_token')
        serializer = self.get_serializer(data={"refresh": refresh_token})
        try:
            serializer.is_valid(raise_exception=True)
        except (TokenError, ValidationError):
            return Response(
                {"detail": "Refresh token invalid or missing"},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        response = Response({"detail": "Token refreshed"})
        set_auth_cookie(response, 'access_token', serializer.validated_data['access'])
        return response
