from rest_framework import serializers
from.models import CustomUser

class RegisterSerializers(serializers.ModelSerializer):
    email=serializers.EmailField()
    class Meta:
        model=CustomUser
        fields=['username','email','password']

    def create(self,validated_data):
        user=CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            # password=validated_data['password']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class LoginSerializers(serializers.Serializer):
    username=serializers.CharField(write_only=True)
    password=serializers.CharField(write_only=True)
