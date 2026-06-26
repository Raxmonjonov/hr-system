from rest_framework import serializers
from .models import Task
from employees.serializers import EmployeeSerializer


class TaskSerializer(serializers.ModelSerializer):
    employee_detail = EmployeeSerializer(source='employee', read_only=True)

    class Meta:
        model = Task
        fields = '__all__'
