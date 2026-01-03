from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from .serializers import *

class ProductView(APIView):
    
    def post(self,request):

        new_product = Product(name=request.data["name"],quantity=request.data["quantity"],price=request.data["price"],gst=request.data["gst"])

        new_product.save()

        return Response("Product added succesfully")

    def get(self,request):

        data = Product.objects.all()

        lst1 = []

        for pro in data:

            dictionary = {
                "name" : pro.name,
                "quantity" : pro.quantity,
                "price" : pro.price,
                "gst" : pro.gst
            }
            
            lst1.append(dictionary)

        return Response(lst1)
    
    def patch(self,request,id):

        data = Product.objects.filter(id = id)

        data.update(name = request.data["name"],quantity = request.data["quantity"],price = request.data["price"],gst = request.data["gst"])

        return Response("data updated successfully")
    
    def delete(self,request,id):

        new_data = Product.objects.get(id = id)

        new_data.delete()

        return Response("Data deleted successfully")

    

class GetProductById(APIView):


    def get(self,request,id):

        pro = Product.objects.get(id = id) 

        lst1=[]

        dictionary = {
            "name" : pro.name,
            "quantity" : pro.quantity,
            "price" : pro.price,
            "gst" : pro.gst
        }

        lst1.append(dictionary)

        return Response(lst1)
    
class NewProductSerializers(APIView):

    def get(self,request):

        all_pro = Product.objects.all()

        pro = ProductSerializers(all_pro,many=True).data

        return Response(pro)

    def post(self,request):

        new_pro = ProductSerializers(data = request.data)       #generics ,, viewset

        if new_pro.is_valid():

            new_pro.save()

            return Response("Data added Successfully")
        else:
            return Response(new_pro.errors)
        
    def put(self,request,id):

        selected_data = Product.objects.get(id = id)

        put_pro = ProductSerializers(selected_data,data=request.data)

        if put_pro.is_valid():

            put_pro.save()

            return Response("Product Updated succesfully")
        else:
            return Response(put_pro.errors)
        
    def patch(self,request,id):

        selected_data = Product.objects.get(id = id)

        put_pro = ProductSerializers(selected_data,data=request.data, partial = True)

        if put_pro.is_valid():
            
            put_pro.save()

            return Response("Product Updated succesfully")
        else:
            return Response(put_pro.errors)
        
    def delete(self,request,id):

        selected_data = Product.objects.get(id = id)
        
        selected_data.delete()

        return Response("Product deleted successfully")

        
class NewProductById(APIView):

    def get(self,request,id):

        selected_data = Product.objects.get(id = id)

        serial_pro = ProductSerializers(selected_data).data

        return Response(serial_pro)