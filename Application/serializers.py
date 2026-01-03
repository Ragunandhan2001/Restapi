from rest_framework.serializers import ModelSerializer
from .models import *

class ProductSerializers(ModelSerializer):

    class Meta:

        model = Product
        fields = "__all__"