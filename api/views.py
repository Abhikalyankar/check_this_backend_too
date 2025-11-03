from django.db.models import Sum, Count
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from .models import (
    Category, Brand, Vendor, Product, Service, Professional, PortfolioItem,
    ProfessionalReview, Order, ContactMessage, ServiceBooking, WishlistItem,
    FavoriteVendor, NewsletterSubscription
)
from .serializers import (
    CategorySerializer, BrandSerializer, VendorSerializer, ProductSerializer,
    ServiceSerializer, ProfessionalSerializer, PortfolioItemSerializer,
    ProfessionalReviewSerializer, OrderSerializer, ContactMessageSerializer,
    ServiceBookingSerializer, WishlistItemSerializer, FavoriteVendorSerializer,
    NewsletterSubscriptionSerializer
)

class ReadOnlyModelViewSet(viewsets.ReadOnlyModelViewSet):
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'title']
    ordering_fields = ['created_at', 'price', 'rating']

class CategoryViewSet(ReadOnlyModelViewSet):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer

class BrandViewSet(ReadOnlyModelViewSet):
    queryset = Brand.objects.all().order_by('name')
    serializer_class = BrandSerializer

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all().order_by('-rating')
    serializer_class = VendorSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name','location']
    ordering_fields = ['rating','created_at']

class ProductViewSet(ReadOnlyModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    search_fields = ['name']
    ordering_fields = ['created_at', 'price', 'rating']

class ServiceViewSet(ReadOnlyModelViewSet):
    queryset = Service.objects.all().order_by('-created_at')
    serializer_class = ServiceSerializer
    search_fields = ['title','description']

class ProfessionalViewSet(viewsets.ModelViewSet):
    queryset = Professional.objects.all().order_by('-created_at')
    serializer_class = ProfessionalSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name','role','location','bio']
    ordering_fields = ['rating','created_at']

class PortfolioItemViewSet(viewsets.ModelViewSet):
    queryset = PortfolioItem.objects.all().order_by('-created_at')
    serializer_class = PortfolioItemSerializer
    permission_classes = [permissions.AllowAny]

class ProfessionalReviewViewSet(viewsets.ModelViewSet):
    queryset = ProfessionalReview.objects.all().order_by('-created_at')
    serializer_class = ProfessionalReviewSerializer
    permission_classes = [permissions.AllowAny]

class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = OrderSerializer
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.AllowAny]

class ServiceBookingViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceBookingSerializer
    permission_classes = [permissions.AllowAny]
    queryset = ServiceBooking.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        # derive amount by service_type quick rules
        stype = self.request.data.get('service_type','consultation')
        amount_map = {'consultation': 0, 'site-visit': 2500, 'full-project': 50000}
        amount = amount_map.get(stype, 0)
        serializer.save(user=user, amount=amount, status='pending', payment_status='unpaid')

class WishlistItemViewSet(viewsets.ModelViewSet):
    serializer_class = WishlistItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return WishlistItem.objects.filter(user=self.request.user).order_by('-created_at')
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class FavoriteVendorViewSet(viewsets.ModelViewSet):
    serializer_class = FavoriteVendorSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return FavoriteVendor.objects.filter(user=self.request.user).order_by('-created_at')
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class NewsletterSubscriptionViewSet(viewsets.ModelViewSet):
    queryset = NewsletterSubscription.objects.all().order_by('-created_at')
    serializer_class = NewsletterSubscriptionSerializer
    permission_classes = [permissions.AllowAny]

# Simple dashboard aggregates for UI cards
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def customer_dashboard(request):
    orders = Order.objects.filter(user=request.user)
    total_spent = orders.aggregate(s=Sum('total'))['s'] or 0
    bookings = ServiceBooking.objects.filter(user=request.user).count()
    wishlist = WishlistItem.objects.filter(user=request.user).count()
    return Response({
        "active_orders": orders.exclude(status='completed').count(),
        "total_spent": total_spent,
        "bookings": bookings,
        "wishlist_count": wishlist,
    })

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def professional_dashboard(request):
    # very light aggregates for demo
    prof = getattr(request.user, 'professional_profile', None)
    bookings_qs = ServiceBooking.objects.filter(professional=prof) if prof else ServiceBooking.objects.none()
    return Response({
        "total_bookings": bookings_qs.count(),
        "completed_projects": bookings_qs.filter(status='completed').count(),
        "reviews": ProfessionalReview.objects.filter(professional=prof).count() if prof else 0,
        "average_rating": ProfessionalReview.objects.filter(professional=prof).aggregate(avg=Sum('rating'))['avg'] or 0,
    })


# === v3 extras ===

from rest_framework.views import APIView
from django.db.models import Q

class VendorDashboardView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        # Demo dashboard data (can be wired to real orders later)
        salesData = [
            {"month":"Jan","sales":45000},
            {"month":"Feb","sales":52000},
            {"month":"Mar","sales":48000},
            {"month":"Apr","sales":61000},
            {"month":"May","sales":58000},
            {"month":"Jun","sales":67000},
        ]
        revenueData = [
            {"month":"Jan","revenue":125000},
            {"month":"Feb","revenue":142000},
            {"month":"Mar","revenue":138000},
            {"month":"Apr","revenue":165000},
            {"month":"May","revenue":158000},
            {"month":"Jun","revenue":182000},
        ]
        recentOrders = [
            {"id":"#BB-12345","customer":"Rajesh Kumar","product":"UltraTech Cement","amount":38500,"status":"Pending"},
            {"id":"#BB-12344","customer":"Priya Sharma","product":"TMT Steel Bars","amount":58500,"status":"Shipped"},
            {"id":"#BB-12343","customer":"Amit Patel","product":"Asian Paints","amount":14550,"status":"Delivered"},
            {"id":"#BB-12342","customer":"Sunita Reddy","product":"Kajaria Tiles","amount":24250,"status":"Processing"},
        ]
        return Response({
            "cards": {
                "total_sales":"₹6.7L",
                "orders":248,
                "average_rating":4.8,
                "performance_score":"94/100",
            },
            "salesData": salesData,
            "revenueData": revenueData,
            "recentOrders": recentOrders,
        })

class StatsView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        return Response({
            "suppliers":"10,000+",
            "contractors":"50,000+",
            "orders_value":"₹500 Cr+",
            "coverage":"28 States"
        })

class TestimonialsView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        return Response([
            {"id":1,"name":"Rajesh Kumar","role":"General Contractor","company":"Kumar Constructions","rating":5,
             "text":"BuildBazaar has transformed how we source materials. The quality is consistent, prices are competitive, and delivery is always on time. Highly recommended for any construction professional.",
             "avatar":"RK"},
            {"id":2,"name":"Priya Sharma","role":"Architect","company":"Sharma Design Studio","rating":5,
             "text":"Finding verified contractors was always a challenge until I discovered BuildBazaar. The platform is incredibly professional and the service providers are top-notch. My go-to platform now!",
             "avatar":"PS"},
            {"id":3,"name":"Amit Patel","role":"Property Developer","company":"Patel Builders & Developers","rating":5,
             "text":"As a property developer, I need reliable suppliers and BuildBazaar delivers every time. The vendor verification process gives me peace of mind. Excellent platform for B2B construction needs.",
             "avatar":"AP"},
            {"id":4,"name":"Sunita Reddy","role":"Interior Designer","company":"Reddy Interiors","rating":5,
             "text":"The variety of materials and the ease of finding specialized services is unmatched. BuildBazaar has become an essential tool for my interior design projects. Customer support is exceptional too!",
             "avatar":"SR"},
        ])

class SearchView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        q = request.GET.get('q', '').strip()
        dtype = request.GET.get('type', 'all')  # all | products | services | vendors
        results = {}
        if not q:
            return Response({"products":[], "services":[], "vendors":[]})
        if dtype in ('all','products'):
            prod_qs = Product.objects.filter(Q(name__icontains=q))
            results['products'] = ProductSerializer(prod_qs, many=True).data
        if dtype in ('all','services'):
            svc_qs = Service.objects.filter(Q(title__icontains=q) | Q(description__icontains=q))
            results['services'] = ServiceSerializer(svc_qs, many=True).data
        if dtype in ('all','vendors'):
            ven_qs = Vendor.objects.filter(Q(name__icontains=q) | Q(location__icontains=q))
            results['vendors'] = VendorSerializer(ven_qs, many=True).data
        return Response(results)

# /api/services/trending/ based on most recent & featured/mocked picks
from rest_framework.decorators import action
class ServiceViewSet(ServiceViewSet):  # extend existing
    @action(detail=False, methods=['get'])
    def trending(self, request):
        qs = Service.objects.all().order_by('-created_at')[:6]
        return Response(ServiceSerializer(qs, many=True).data)
