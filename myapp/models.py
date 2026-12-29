from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    phone = models.CharField(max_length=20)
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    address = models.TextField()
    pic = models.CharField(max_length=100)

class Pharmacy(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    place = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    licence_number = models.CharField(max_length=100)
    licence = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    date = models.DateField(auto_now_add=True)

class MedicineCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class Medicine(models.Model):
    category_id = models.ForeignKey(MedicineCategory,on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    brand_name = models.CharField(max_length=150)
    generic_name = models.CharField(max_length=150)
    active_ingredients = models.TextField()
    uses = models.TextField()
    side_effects = models.TextField()
    precautions = models.TextField()
    warnings = models.TextField()
    storage = models.TextField()
    medicine_type = models.CharField(max_length=10)
    image = models.CharField(max_length=100)

class MedicineInteraction(models.Model):
    medicine1_id = models.ForeignKey(Medicine,on_delete=models.CASCADE, related_name="interaction_medicine1")
    medicine2_id = models.ForeignKey(Medicine,on_delete=models.CASCADE, related_name="interaction_medicine2")
    severity = models.CharField(max_length=30)
    description = models.TextField()
    warning = models.TextField()
    reference = models.TextField()
    date = models.DateField(auto_now_add=True)

class SafetyAlert(models.Model):
    medicine_id = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    description = models.TextField()
    date = models.DateField(auto_now_add=True)

class Inventory(models.Model):
    pharmacy_id = models.ForeignKey(Pharmacy,on_delete=models.CASCADE)
    medicine_id = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.FloatField()
    status = models.CharField(max_length=20)

class StockMovement(models.Model):
    inventory_id = models.ForeignKey(Inventory,on_delete=models.CASCADE)
    movement_type = models.CharField(max_length=20)
    quantity = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)

class MedicineImage(models.Model):
    medicine_id = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    image = models.CharField(max_length=100)
    image_type = models.CharField(max_length=30)
    date = models.DateField(auto_now_add=True)

class SearchHistory(models.Model):
    user_id = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    search = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)

class Cart(models.Model):
    user_id = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    inventory_id = models.ForeignKey(Inventory,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)

class Order(models.Model):
    user_id = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    pharmacy_id = models.ForeignKey(Pharmacy,on_delete=models.CASCADE)
    order_type = models.CharField(max_length=20)
    address = models.TextField()
    total_amount = models.FloatField()
    status = models.CharField(max_length=30)
    date = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order_id = models.ForeignKey(Order,on_delete=models.CASCADE)
    medicine_id = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()

class Prescription(models.Model):
    order_id = models.ForeignKey(Order,on_delete=models.CASCADE)
    prescription = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    remarks = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

class Payment(models.Model):
    order_id = models.ForeignKey(Order,on_delete=models.CASCADE)
    amount = models.FloatField()
    payment_method = models.CharField(max_length=30)
    transaction_id = models.CharField(max_length=200)
    status = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

class IdentificationFeedback(models.Model):
    user_id = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    predicted_medicine = models.CharField(max_length=150)
    correct_medicine_id = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    confidence = models.FloatField()
    remarks = models.TextField()
    status = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

