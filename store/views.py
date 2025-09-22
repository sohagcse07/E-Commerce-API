from django.contrib.auth.models import User
from rest_framework.decorators import api_view , permission_classes
from rest_framework.response import Response
from rest_framework import status , generics , permissions
from .serializers import ProductSerializer , CartSerializer
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem, Product


@api_view(["POST"])
def signup(request):

    username = request.data.get("username")
    password = request.data.get("password")
    email = request.data.get("email")

    if not username or not password:
        return Response({"error": "Username and password required"}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already taken"}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, password=password, email=email)
    return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)




# Product List + Create
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method == "POST":  # Only admin can add product
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

# Product Retrieve + Update + Delete
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:  # Only admin can update/delete
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]
    



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    serializer = CartSerializer(cart)
    return Response(serializer.data)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    product_id = request.data.get("product_id")
    quantity = int(request.data.get("quantity", 1))

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

    cart, created = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    item.quantity += quantity
    item.save()

    return Response({"message": f"{product.name} added to cart"})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def remove_from_cart(request):
    product_id = request.data.get("product_id")

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

    cart = Cart.objects.get(user=request.user)
    try:
        item = CartItem.objects.get(cart=cart, product=product)
        item.delete()
    except CartItem.DoesNotExist:
        return Response({"error": "Item not in cart"}, status=status.HTTP_400_BAD_REQUEST)

    return Response({"message": f"{product.name} removed from cart"})
