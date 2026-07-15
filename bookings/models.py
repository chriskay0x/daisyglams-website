from django.db import models

class Appointment(models.Model):
    SERVICE_CHOICES = [
        ('acrylic', 'Acrylic Nails'),
        ('gel', 'Gel Polish'),
        ('pedicure', 'Spa Pedicure'),
        ('custom', 'Custom Design'),
    ]

    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=20)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES, default='acrylic')
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    payment_proof = models.ImageField(upload_to='payment_proofs/')
    is_confirmed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.appointment_date}"