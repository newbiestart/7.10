from rest_framework.views import APIView
from rest_framework.response import Response    
from .serializers import RegisterSerializer, LoginSerializer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework_simplejwt.tokens import RefreshToken


class RegisterAPIView(APIView):
    serializer_class = RegisterSerializer
    def post(self, request):

        serializer = self.serializer_class(data=request.data)    
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')

        user = User(username=username)
        user.set_password(password)
        user.save()

        data = {

            "status":True,
            "message": "user registerd successfully" 
        }
       

        return Response(data)  
    


class LoginAPIView(APIView):
    serialzer_class = LoginSerializer   
    def post(self, reuqest):
        serializer = self.serialzer_class(data=reuqest.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)

            data = {
                "status": True,
                "message": "User logged successfully",
                "token": {
                    "access": str(refresh.access_token),
                    "refresh": str(refresh)
                }
            }

            return Response(data)