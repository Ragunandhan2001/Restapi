from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import generics
from .models import *
from .serializers import *
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated

class SignupView(APIView):

    def post(self,request):

        user_data = User(username=request.data["username"],password=request.data["password"])

        user_data.set_password(request.data["password"])

        user_data.save()

        return Response("User added successfully")
    

class Signupcheck(APIView):

    permission_classes = [IsAuthenticated]

    def post(self,request):

        var = authenticate(username = request.data["username"],password=request.data["password"])

        if var is not None:
            return Response("Your are allowed to login")
        else:
            return Response("Your are not allowed to login")

class TaskView(APIView):

    def post(self,request):

            new_pro = TaskSerializers(data = request.data)       #generics ,, viewset

            if new_pro.is_valid():

                new_pro.save()

                return Response("Data added Successfully")
            else:
                return Response(new_pro.errors)
    
    def get(self,request):

        all_pro = TaskDetail.objects.all()

        pro = TaskSerializers(all_pro,many=True).data

        return Response(pro)
    


class EmployeeViewSet(ModelViewSet):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

class EmployeeListCreate(generics.ListCreateAPIView):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

class EmployeeRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

class EmployeeListView(generics.ListAPIView):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers


