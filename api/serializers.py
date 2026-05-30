from rest_framework import serializers
from .models import*

class Registerserializers(serializers.ModelSerializer):
    class Meta:
        model = Register
        fields = '__all__'

class Loginserializers(serializers.ModelSerializer):
    class Meta:
        model = Login
        fields = '__all__'

class Productserializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class Wishlistserializers(serializers.ModelSerializer):
    class Meta:
        model = Wishlist
        fields = '__all__'

class Cartserializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'

        