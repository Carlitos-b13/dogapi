from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Dog
from .serializers import DogSerializer


# ==============================
# 1. GET ALL + FILTROS + ORDERING
# ==============================
@api_view(['GET'])
def get_dogs(request):

    dogs = Dog.objects.all()

    # QUERY PARAMETERS (filtros)
    min_age = request.GET.get('min_age')
    max_age = request.GET.get('max_age')
    vaccinated = request.GET.get('vaccinated')
    adopted = request.GET.get('adopted')
    size = request.GET.get('size')

    # ORDERING
    ordering = request.GET.get('ordering')

    try:
        if min_age:
            dogs = dogs.filter(age__gte=int(min_age))

        if max_age:
            dogs = dogs.filter(age__lte=int(max_age))

        if vaccinated is not None:
            dogs = dogs.filter(vaccinated=vaccinated.lower() == 'true')

        if adopted is not None:
            dogs = dogs.filter(adopted=adopted.lower() == 'true')

        if size:
            dogs = dogs.filter(size__iexact=size)

        if ordering:
            dogs = dogs.order_by(ordering)

    except:
        return Response({
            "message": "Invalid filters"
        }, status=status.HTTP_400_BAD_REQUEST)

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Dogs retrieved successfully",
        "total": dogs.count(),
        "data": serializer.data
    })


# ==============================
# 2. GET BY ID (PATH PARAM)
# ==============================
@api_view(['GET'])
def get_dog(request, id):

    try:
        dog = Dog.objects.get(id=id)

    except Dog.DoesNotExist:
        return Response({
            "message": "Dog not found"
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(dog)

    return Response({
        "message": "Dog retrieved successfully",
        "data": serializer.data
    })


# ==============================
# 3. FILTER BY BREED
# ==============================
@api_view(['GET'])
def dogs_by_breed(request, breed):

    dogs = Dog.objects.filter(breed__iexact=breed)

    if not dogs.exists():
        return Response({
            "message": "No dogs found for this breed"
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Dogs by breed",
        "total": dogs.count(),
        "data": serializer.data
    })


# ==============================
# 4. SEARCH BY NAME (LIKE)
# ==============================
@api_view(['GET'])
def search_dogs(request, name):

    dogs = Dog.objects.filter(name__icontains=name)

    if not dogs.exists():
        return Response({
            "message": "No dogs found"
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Search results",
        "total": dogs.count(),
        "data": serializer.data
    })



@api_view(['GET'])
def adoptable_dogs(request):

    dogs = Dog.objects.filter(adopted=False, vaccinated=True)

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Adoptable dogs",
        "total": dogs.count(),
        "data": serializer.data
    })



@api_view(['GET'])
def high_energy_dogs(request):

    dogs = Dog.objects.filter(energy__iexact='high')

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "High energy dogs",
        "total": dogs.count(),
        "data": serializer.data
    })