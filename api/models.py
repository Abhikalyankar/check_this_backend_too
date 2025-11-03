from django.db import models
from django.contrib.auth.models import User

ROLE_CHOICES = [
    ('customer', 'Customer'),
    ('vendor', 'Vendor'),
    ('professional', 'Professional'),
]

class Timestamped(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class Profile(Timestamped):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.URLField(blank=True)
    verified = models.BooleanField(default=False)
    location = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Category(Timestamped):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name

class Brand(Timestamped):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self):
        return self.name

class Vendor(Timestamped):
    name = models.CharField(max_length=200, unique=True)
    rating = models.FloatField(default=0)
    location = models.CharField(max_length=120, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    def __str__(self): return self.name

class Product(Timestamped):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    rating = models.FloatField(default=0)
    image = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    def __str__(self):
        return self.name

class Service(Timestamped):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='services')
    description = models.TextField(blank=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    def __str__(self):
        return self.title

class Professional(Timestamped):
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='professional_profile')
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=100)  # Architect, Interior Designer, etc.
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    rating = models.FloatField(default=0)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    bio = models.TextField(blank=True)
    image = models.URLField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    verified = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.name} - {self.role}"

class PortfolioItem(Timestamped):
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE, related_name='portfolio')
    title = models.CharField(max_length=200)
    image = models.URLField(blank=True)
    description = models.TextField(blank=True)
    year = models.CharField(max_length=10, blank=True)

class ProfessionalReview(Timestamped):
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    client_name = models.CharField(max_length=120, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    date_label = models.CharField(max_length=40, blank=True)

class Order(Timestamped):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, default='pending')
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

class ContactMessage(Timestamped):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    def __str__(self):
        return f"{self.subject} from {self.email}"

SERVICE_TYPE_CHOICES = [
    ('consultation','Free Consultation'),
    ('site-visit','Site Visit'),
    ('full-project','Full Project'),
]

BOOKING_STATUS = [
    ('pending','Pending'),
    ('confirmed','Confirmed'),
    ('completed','Completed'),
    ('cancelled','Cancelled'),
]

PAYMENT_STATUS = [
    ('unpaid','Unpaid'),
    ('paid','Paid'),
    ('refunded','Refunded'),
]

class ServiceBooking(Timestamped):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')
    professional = models.ForeignKey(Professional, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES, default='consultation')
    scheduled_date = models.DateField(null=True, blank=True)
    time_slot = models.CharField(max_length=20, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='unpaid')
    # customer details
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=120, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    project_type = models.CharField(max_length=120, blank=True)
    budget_range = models.CharField(max_length=120, blank=True)
    property_size = models.CharField(max_length=120, blank=True)
    additional_notes = models.TextField(blank=True)
    agree_to_terms = models.BooleanField(default=False)

class WishlistItem(Timestamped):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by')

class FavoriteVendor(Timestamped):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorite_vendors')
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='followers')

class NewsletterSubscription(Timestamped):
    email = models.EmailField(unique=True)
    active = models.BooleanField(default=True)
