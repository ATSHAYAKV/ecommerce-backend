from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Cart
from .serializers import CartSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    serializer = CartSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # ✅ THIS LINE FIXES YOUR ERROR
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_cart(request):
    items = Cart.objects.filter(user=request.user)
    serializer = CartSerializer(items, many=True)
    return Response(serializer.data)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_cart(request, id):
    try:
        cart_item = Cart.objects.get(id=id, user=request.user)
    except Cart.DoesNotExist:
        return Response({"error": "Cart item not found"}, status=404)

    serializer = CartSerializer(cart_item, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_cart(request, id):
    try:
        cart_item = Cart.objects.get(id=id, user=request.user)
    except Cart.DoesNotExist:
        return Response({"error": "Cart item not found"}, status=404)

    cart_item.delete()
    return Response({"message": "Cart item removed"})
