from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from api import views as api_views

router = routers.DefaultRouter()
router.register(r'categories', api_views.CategoryViewSet, basename='category')
router.register(r'brands', api_views.BrandViewSet, basename='brand')
router.register(r'vendors', api_views.VendorViewSet, basename='vendor')
router.register(r'products', api_views.ProductViewSet, basename='product')
router.register(r'services', api_views.ServiceViewSet, basename='service')
router.register(r'professionals', api_views.ProfessionalViewSet, basename='professional')
router.register(r'portfolio', api_views.PortfolioItemViewSet, basename='portfolio')
router.register(r'pro-reviews', api_views.ProfessionalReviewViewSet, basename='pro-review')
router.register(r'orders', api_views.OrderViewSet, basename='order')
router.register(r'contacts', api_views.ContactMessageViewSet, basename='contact')
router.register(r'bookings', api_views.ServiceBookingViewSet, basename='booking')
router.register(r'wishlist', api_views.WishlistItemViewSet, basename='wishlist')
router.register(r'newsletter', api_views.NewsletterSubscriptionViewSet, basename='newsletter')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/dashboard/customer/', api_views.customer_dashboard, name='customer-dashboard'),
    path('api/dashboard/professional/', api_views.professional_dashboard, name='professional-dashboard'),
    path('api/auth/', include('api.auth_urls')),
]

from api.views import VendorDashboardView, StatsView, TestimonialsView, SearchView

urlpatterns += [
    path('api/dashboard/vendor/', VendorDashboardView.as_view(), name='vendor-dashboard'),
    path('api/stats/', StatsView.as_view(), name='stats'),
    path('api/testimonials/', TestimonialsView.as_view(), name='testimonials'),
    path('api/search/', SearchView.as_view(), name='search'),
]
