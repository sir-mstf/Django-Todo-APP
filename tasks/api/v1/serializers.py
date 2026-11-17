from rest_framework import serializers
from ... import models


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Todo
        fields = ['owner', 'title', 'description', 'status', 'start_date_time', 'id']
        read_only_fields = ['owner']

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)

