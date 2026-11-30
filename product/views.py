from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Category, Product, Review
from .serializers import  CategorySerializer, ProductSerializer, ReviewSerializer

@api_view(http_method_names=['CET', 'POST'])
def product_list_api_view(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        list_ = CategorySerializer(categories, many=True).data

        return Response(data=list_)

    elif request.method == 'POST':
       name = request.data.get('name')

       category = Category.objects.create(name=name)
       return Response(status=status.HTTP_201_CREATED,
                       data=CategorySerializer(category).data)