from django.db import models
from django.core.exceptions import ValidationError
from apps.properties.models import Bed
# Create your models here.

class Tenant(models.Model):
    STAY_TYPE_CHOICE = (
        ('MONTHLY','Monthly'),
        ('DAILY','Daily')   
    )
    STATUS_CHOICE = (
        ('ACTIVE','Active'),
        ('NOTICE','Notice'),
        ('LEFT','Left'),
    )
    bed = models.OneToOneField(Bed,on_delete=models.CASCADE,related_name='tenant')
    name = models.CharField(max_length=50)
    mobile_number = models.CharField(max_length=15)
    stay_type = models.CharField(max_length=10,choices=STAY_TYPE_CHOICE,default='MONTHLY')
    rent_amount = models.DecimalField(max_digits=8,decimal_places=2)
    advance_amount = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    check_in_date = models.DateField()
    expected_checkout_date = models.DateField(null=True,blank=True)
    actual_checkout_date = models.DateField(null=True,blank=True)
    status = models.CharField(max_length=10,choices=STATUS_CHOICE,default='ACTIVE')
    cerated_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not self.pk and self.bed.status != 'VACANT':
            raise ValidationError("This bed is not vacant")
        
        if self.stay_type == "DAILY" and not self.expected_checkout_date :
            raise ValidationError("Daily stay requires expected checkout date")
    def save(self,*args,**kwargs):
        is_new = self.pk is None
        self.full_clean()
        super().save(*args,**kwargs)
        if is_new:
            self.bed.status = 'OCCUPIED'
            self.bed.save()
    def mark_as_left(self,checkout_date):
        self.status = 'LEFT'
        self.actual_checkout_date = checkout_date
        self.save()

        self.bed.status = 'VACANT'
        self.save()

    def __str__(self):
        return f"{self.name} ({self.bed})"


