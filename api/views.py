from rest_framework import generics
from .models import*
from .serializers import*

# Create your views here.
class RegisterListCreateView(generics.ListCreateAPIView):
    queryset = Register.objects.all()
    serializer_class = Registerserializers

class RegisterRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Register.objects.all()
    serializer_class = Registerserializers

class LoginListCreateView(generics.ListCreateAPIView):
    queryset = Login.objects.all()
    serializer_class = Loginserializers

class LoginRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Login.objects.all()
    serializer_class = Loginserializers

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = Productserializers

class ProductRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = Productserializers

class WishlistListCreateView(generics.ListCreateAPIView):
    queryset = Wishlist.objects.all()
    serializer_class = Wishlistserializers

class WishlistRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Wishlist.objects.all()
    serializer_class = Wishlistserializers
    
class CartListCreateView(generics.ListCreateAPIView):
    queryset = Cart.objects.all()
    serializer_class = Cartserializers

class CartRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cart.objects.all()
    serializer_class = Cartserializers
    