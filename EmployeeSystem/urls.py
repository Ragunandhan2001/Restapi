from django.urls import path,include
from .views import *
from .routers import *
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path("empapi/",include(employee_router.urls)),
    path("generic/",EmployeeListCreate.as_view()),
    path("getgeneric/",EmployeeListView.as_view()),
    path("signuppage/",SignupView.as_view()),
    path("generic/<int:pk>/",EmployeeRetrieveUpdateDestroyView.as_view()),
    path("check/",Signupcheck.as_view()),
    path("token/",TokenObtainPairView.as_view()),
    path("refresh/",TokenRefreshView.as_view()),
    path("taskname/",TaskView.as_view()),
]
