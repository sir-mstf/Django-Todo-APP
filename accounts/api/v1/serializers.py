from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.core import exceptions
from ... import models


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.CharField(read_only=True)

    class Meta:
        model = models.User
        fields = ['id', 'email', 'first_name', 'last_name', 'avatar']


class EmailForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)


class ResetPasswordSerializer(serializers.Serializer):
    password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, data):
        password = data['password']
        confirm_password = data['confirm_password']
        if password != confirm_password:
            raise serializers.ValidationError('Passwords are not match')
        try:
            validate_password(password)
        except exceptions.ValidationError as e:
            raise serializers.ValidationError({'password': list(e.messages)})
        return data


class CreateUserSerializer(serializers.ModelSerializer):
    # password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True)
    class Meta:
        model = models.User
        fields = ['email', 'password', 'confirm_password']

    def validate(self, data):
        password = data['password']
        confirm_password = data['confirm_password']
        if password != confirm_password:
            raise serializers.ValidationError('Passwords are not match')
        try:
            validate_password(password)
        except exceptions.ValidationError as e:
            raise serializers.ValidationError({'password': list(e.messages)})
        return data

    # def create(self, validated_data):
    #     user_name = validated_data.get('email')
    #     del validated_data['confirm_password']
    #     user = models.User.objects.create_user(username=user_name, **validated_data)
    #     return user
