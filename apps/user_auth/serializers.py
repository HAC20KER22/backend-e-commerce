from rest_framework import serializers
from apps.user_auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)

    class Meta: 
        model = User
        fields = ['username', 'email', 'password', 'phone_number', 'full_name']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)