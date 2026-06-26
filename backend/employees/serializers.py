from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    task_count = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = '__all__'

    def get_task_count(self, obj):
        return obj.tasks.count()
