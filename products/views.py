from .serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics
from .models import Product



class productAPI(APIView):
    def get(self, request):
        queryset = Product.objects.all()
        serializer = ProductSerializer(queryset, many=True)
        return Response({'result': serializer.data})

class isStarAPI(APIView):
    def get(self, request):
        queryset = Product.objects.all().filter(isStar=True)
        serializer = ProductSerializer(queryset, many=True)
        return Response({'result': serializer.data})


class productDetail(APIView):
    def post(self, request):
        pass
    
    def get(self, request):
        pass