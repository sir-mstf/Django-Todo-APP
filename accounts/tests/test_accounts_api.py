from django.test import TestCase
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from ..models import User

# Create your tests here.

@pytest.fixture
def client():
    client = APIClient()
    return client

@pytest.fixture
def user():
    user = User.objects.create_user(email='test@test.com', username='test@test.com', password='A\@56700432')
    return user

@pytest.mark.django_db
class TestAccounts:

    def test_api_jwt_login_200(self, client, user):
        url = reverse('accounts:api-v1:token_obtain_pair')
        response = client.post(url, data={'username': 'test@test.com', 'password': 'A\@56700432'})
        assert response.status_code == status.HTTP_200_OK

    def test_api_jwt_token_verify_200(self, client, user):
        url = reverse('accounts:api-v1:token_obtain_pair')
        response = client.post(url, data={'username': 'test@test.com', 'password': 'A\@56700432'})
        token = response.data['access']
        url = reverse('accounts:api-v1:token_verify')
        client.post(url, data={'token': token})
        assert response.status_code == status.HTTP_200_OK
