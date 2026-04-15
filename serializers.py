class ProductSerializer(serializers.ModelSerializer):
    price_with_tax = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'price_with_tax']

    def get_price_with_tax(self, obj):
        return obj.price * 1.12
