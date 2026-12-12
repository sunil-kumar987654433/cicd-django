from rest_framework import serializers
from account.models import CustomUser
from django.contrib.auth.password_validation import validate_password

class UserRegisterSerialiser(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True, validators=[validate_password])
    password = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUser
        fields = ("email", 'password', 'password2')
    extra_field_kwargs = {
        "password2": {"write_only": True, 'required': True},
        'password': {"write_only": True, 'required': True}
    }

    def validate(self, attrs):
        email = attrs.get("email")
        try:
            email=CustomUser.objects.get(email=email)
            raise serializers.ValidationError({
                "msg":'email alleady exist'
            })
        except CustomUser.DoesNotExist:
            password = attrs.get("password")
            password2 = attrs.get("password2")
            if password != password2:
                raise serializers.ValidationError({
                                "msg":'both password must be equal'
                            })
        return attrs
    def create(self, validated_data):
        validated_data.pop("password2")

        user= CustomUser.objects.create_user(**validated_data)
        return user
        

class UserLoginSerialiser(serializers.Serializer):
    email = serializers.CharField()
    password = serializers.CharField()
    extra_fields_kwargs = {
        "email": {"required": True, 'write_only': True},
        "password": {"required": True, 'write_only': True},
    }
