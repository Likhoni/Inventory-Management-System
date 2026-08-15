from decimal import Decimal
from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import User, CustomerCategory, Customer, Product, Invoice, InvoiceItem


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "email", "password", "first_name", "last_name", "phone", "address"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        return User.objects.create_user(password=password, **validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "phone", "address"]
        read_only_fields = ["id", "email"]


class CustomerCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerCategory
        fields = "__all__"

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Category name must contain at least 2 characters.")
        return value.strip()


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Customer name is too short.")
        return value.strip()


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ["created_at"]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value

    def validate_sku(self, value):
        value = value.strip().upper()
        if not value:
            raise serializers.ValidationError("SKU is required.")
        return value


class InvoiceItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.ReadOnlyField()

    class Meta:
        model = InvoiceItem
        fields = ["id", "product", "quantity", "price", "subtotal"]

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than 0.")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value


class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True)
    created_by = serializers.ReadOnlyField(source="created_by.email")
    total_amount = serializers.ReadOnlyField()

    class Meta:
        model = Invoice
        fields = [
            "id", "invoice_number", "customer", "created_by",
            "created_at", "total_amount", "items"
        ]
        read_only_fields = ["created_at", "total_amount", "created_by"]

    def validate_invoice_number(self, value):
        if not value.strip():
            raise serializers.ValidationError("Invoice number is required.")
        return value.strip().upper()

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("At least one invoice item is required.")
        return value

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        invoice = Invoice.objects.create(
            created_by=self.context["request"].user,
            **validated_data
        )

        total = Decimal("0.00")
        for item_data in items_data:
            item = InvoiceItem.objects.create(invoice=invoice, **item_data)
            total += item.subtotal

        invoice.total_amount = total
        invoice.save(update_fields=["total_amount"])
        return invoice


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            request=self.context.get("request"),
            username=attrs["email"],
            password=attrs["password"],
        )
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        if not user.is_active:
            raise serializers.ValidationError("This account is inactive.")
        attrs["user"] = user
        return attrs
