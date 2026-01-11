from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from ..serializers import ProductSerializers
from ..models import Product

# Create your views here.
@api_view(['POST','GET'])
def product_view(request):
    if request.method == 'POST':
        serializer = ProductSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':"Data posted successfully!!",'data':serializer.data},status=status.HTTP_201_CREATED)

        else:
            return Response({'error':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'GET':
        product = Product.objects.all()
        serializer = ProductSerializers(product,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)