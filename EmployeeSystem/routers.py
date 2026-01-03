from rest_framework.routers import DefaultRouter
from .views import *

employee_router = DefaultRouter()
employee_router.register(r"employee",EmployeeViewSet)