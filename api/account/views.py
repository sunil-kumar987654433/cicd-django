
from account.models import CustomUser
from rest_framework.viewsets import ModelViewSet
from api.account.serializer import UserRegisterSerialiser, UserLoginSerialiser
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed

class RegisterUserViewSet(ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserRegisterSerialiser
    http_method_names = ['post']

class SignInUserViewSet(ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserLoginSerialiser
    http_method_names = ['post']


    def get_tokens_for_user(self,user):
        if not user.is_active:
            raise AuthenticationFailed("User is not active")

        refresh = RefreshToken.for_user(user)

        return {
            "uuid": user.key,
            "email": user.email,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }

    def create(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            data=serializer.validated_data
            user = CustomUser.objects.get(email=data.get("email"))
            if user and user.check_password(data.get("password")):
                token = self.get_tokens_for_user(user)
                return Response(token, status=status.HTTP_200_OK)
            else:
                return Response({
                    "msg": 'Invalid email or password'
                }, status=status.HTTP_403_FORBIDDEN)

            
        return Response({
            "error": serializer.errors()
        },status=status.HTTP_400_BAD_REQUEST)