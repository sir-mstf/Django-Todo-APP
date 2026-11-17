# from django.test import TestCase
import pytest
from rest_framework import status
from rest_framework.test import APIClient
from django.urls import reverse
from datetime import datetime
from accounts.models import User


@pytest.fixture
def client():
    client = APIClient()
    return client

@pytest.fixture
def user():
    user = User.objects.create_user(email='test@test.com', username='test', password='A\@5670098')
    return user

@pytest.mark.django_db
class TestTasks:

    def test_list_todo_api_401(self, client):
        url = reverse('tasks:api-v1:todos-list')
        response = client.get(url)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_list_todo_api_200(self, client, user):
        url = reverse('tasks:api-v1:todos-list')
        client.force_authenticate(user)
        response = client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_create_todo_api_401(self, client, user):
        url = reverse('tasks:api-v1:todos-list')
        response = client.post(url, data={
            'title': 'test', 'description': 'test',
            'status': 'pending', 'start_date_time': datetime.now()
        })
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_todo_api_201(self, client, user):
        url = reverse('tasks:api-v1:todos-list')
        client.force_authenticate(user)
        response = client.post(url, data={
            'title': 'test', 'description': 'test',
            'status': 'pending', 'start_date_time': datetime.now()
        })
        assert response.status_code == status.HTTP_201_CREATED
