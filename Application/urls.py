from django.urls import path
from .views import *

urlpatterns = [
    path("products/",ProductView.as_view()),
    path("products/<int:id>/",ProductView.as_view()),
    path("product/<int:id>/",GetProductById.as_view()),
    path("newproduct/",NewProductSerializers.as_view()),
    path("newproduct/<int:id>/",NewProductSerializers.as_view()),
    path("newthings/<int:id>/",NewProductById.as_view()),
]
