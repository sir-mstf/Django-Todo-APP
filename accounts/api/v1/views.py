import jwt
from rest_framework import generics
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken
# from django.core.mail import send_mail
from mail_templated import EmailMessage
from django.conf import settings
# from django.core import exceptions
from jwt import exceptions
from ..utils import EmailThreading
from . import serializers
from ... import models


class ProfileApiView(generics.RetrieveUpdateAPIView):
    serializer_class = serializers.ProfileSerializer
    queryset = models.User.objects.all()

    def get_object(self):
        queryset = self.get_queryset()
        obj = get_object_or_404(queryset, id=self.request.user.id)
        return obj


class EmailForgotPasswordApiView(generics.GenericAPIView):
    serializer_class = serializers.EmailForgotPasswordSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        try:
            user_obj = models.User.objects.get(email=email)
        except models.User.DoesNotExist:
            raise ValidationError({'details': 'User does not exist!'})
        # send_mail(
        #     "Subject here",
        #     "Here is the message.",
        #     "from@example.com",
        #     [user_obj.email],
        #     fail_silently=False,
        # )
        token = self.get_token_for_user(user_obj)
        message = EmailMessage('email/forgot-password.tpl', {'token': token},
                               'todo.app@django.com', [email,])
        EmailThreading(message).start()
        return Response(data={'details': 'email was sent'})

    def get_token_for_user(self, user):
        refresh = RefreshToken.for_user(user)
        return str(refresh.access_token)


class ResetPasswordApiView(generics.GenericAPIView):
    serializer_class = serializers.ResetPasswordSerializer

    def get_user_from_token(self, token):
        try:
            payload = jwt.decode(token,
                                 settings.SECRET_KEY,
                                 algorithms=['HS256']
                                 )
        except exceptions.ExpiredSignatureError:
            raise ValidationError({
                'token': 'Token has been expired'
            })
        except exceptions.InvalidSignatureError:
            raise ValidationError({
                'token': 'token is not valid'
            })
        return models.User.objects.get(id=payload.get('user_id'))

    def get(self, request, *args, **kwargs):
        user_obj = self.get_user_from_token(kwargs['token'])
        return Response({'details': 'please set your new password'})

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_obj = self.get_user_from_token(kwargs['token'])
        user_obj.set_password(serializer.validated_data['password'])
        user_obj.save()
        return Response({'details': 'your password was changed successfully'})


class CreateUserApiView(generics.CreateAPIView):
    serializer_class = serializers.CreateUserSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_obj = models.User.objects.create_user(username=serializer.validated_data['email'],
                                                   email=serializer.validated_data['email'],
                                                   password=serializer.validated_data['password'])
        user_obj.save()
        return Response({'details': 'user was created'})

