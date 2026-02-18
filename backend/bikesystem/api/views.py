from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from bikes.models import Bike
from .serializers import BikeSerializer

@api_view(['GET'])
def get_bikes(request):
    bikes = Bike.objects.all()
    serializer = BikeSerializer(bikes, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def filter_bikes(request):

    budget = request.data.get('budget')
    mileage = request.data.get('mileage')
    emi = request.data.get('emi')
    brand = request.data.get('brand')

    bikes = Bike.objects.filter(
        price__lte=budget,
        mileage__gte=mileage,
        emi__lte=emi
    )

    if brand:
        bikes = bikes.filter(brand__icontains=brand)

    serializer = BikeSerializer(bikes, many=True)
    return Response(serializer.data)
