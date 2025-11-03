from django.contrib import admin
from .models import (
    Category, Brand, Vendor, Product, Service, Professional, PortfolioItem,
    ProfessionalReview, Order, OrderItem, ContactMessage, Profile, ServiceBooking,
    WishlistItem, FavoriteVendor, NewsletterSubscription
)
admin.site.register([Category, Brand, Vendor, Product, Service, Professional, PortfolioItem,
                     ProfessionalReview, Order, OrderItem, ContactMessage, Profile,
                     ServiceBooking, WishlistItem, FavoriteVendor, NewsletterSubscription])
