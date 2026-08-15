from django.contrib.auth import login, logout
from django.db.models import Sum, Count
from django.db.models.functions import Coalesce
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import User, CustomerCategory, Customer, Product, Invoice
from .serializers import (
    UserRegistrationSerializer,
    UserProfileSerializer,
    CustomerCategorySerializer,
    CustomerSerializer,
    ProductSerializer,
    InvoiceSerializer,
    LoginSerializer,
)
from .permissions import IsAuthorizedEditor, IsInvoiceAuthorized


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        login(request, serializer.validated_data["user"])
        return Response({
            "message": "Login successful",
            "user": UserProfileSerializer(serializer.validated_data["user"]).data,
        })


class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response({"message": "Logout successful"})


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer

    def get_object(self):
        return self.request.user


class CustomerCategoryListCreateView(generics.ListCreateAPIView):
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer


class CustomerCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer


class CustomerListCreateView(generics.ListCreateAPIView):
    queryset = Customer.objects.select_related("category").all()
    serializer_class = CustomerSerializer


class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.select_related("category").all()
    serializer_class = CustomerSerializer


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthorizedEditor]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthorizedEditor]


class InvoiceListCreateView(generics.ListCreateAPIView):
    queryset = Invoice.objects.prefetch_related("items").select_related("customer", "created_by")
    serializer_class = InvoiceSerializer
    permission_classes = [IsInvoiceAuthorized]


class InvoiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Invoice.objects.prefetch_related("items").select_related("customer", "created_by")
    serializer_class = InvoiceSerializer
    permission_classes = [IsInvoiceAuthorized]


class InvoiceReportView(APIView):
    def get(self, request):
        summary = Invoice.objects.aggregate(
            total_invoices=Count("id"),
            total_sales=Coalesce(Sum("total_amount"), 0),
        )

        products_sold = Invoice.objects.filter(items__isnull=False).aggregate(
            total_products_sold=Coalesce(Sum("items__quantity"), 0)
        )["total_products_sold"]

        return Response({
            "total_invoices": summary["total_invoices"],
            "total_sales": summary["total_sales"],
            "total_products_sold": products_sold,
        })
