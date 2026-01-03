from rest_framework.serializers import ModelSerializer
from .models import *

class EmployeeSerializers(ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

class TaskSerializers(ModelSerializer):

    employee_reference = EmployeeSerializers()

    class Meta:

        model = TaskDetail
        fields = "__all__"

class EmployeeTaskSerializers(ModelSerializer):

    employee_reference = EmployeeSerializers()

    class Meta:

        model = TaskDetail
        fields = "__all__"

    
