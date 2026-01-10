from django.db import models
from django.db.models import Sum
from apps.tenants.models import *
# Create your models here.

class RentLedger(models.Model):
    tenant = models.ForeignKey(Tenant,on_delete=models.CASCADE,related_name='rent_ledger')
    period_start = models.DateField()
    period_end = models.DateField()
    rent_amount = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    is_generated = models.BooleanField(default=True)
    is_settled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('tenant','period_start','period_end')
        ordering = ['-period_start']

    def total_paid(self):
        return self.payments.aggregate(
            total = Sum('amount_paid')
        )['total'] or 0
    def due_amount(self):
        return self.rent_amount - self.total_paid()
    
    def save(self,*args,**kwargs):
        super().save(*args,**kwargs)
        
        
    def __str__(self):
        return f"{self.tenant} | {self.period_start} -> {self.period_end}"
    

class Payment(models.Model):
    tenant = models.ForeignKey(Tenant,on_delete=models.CASCADE,related_name='payments')
    ledger = models.ForeignKey(RentLedger,on_delete=models.CASCADE,related_name='payments',null=True,blank=True)
    amount_paid = models.DecimalField(max_digits=8,decimal_places=2)
    payment_date = models.DateField()
    payment_mode = models.CharField(max_length=20,choices=(
        ('CASH','Cash'),
        ('UPI','UPI'),
        ('BANK','Bank Transfer'),
    ))
    remarks = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self,*args,**kwargs):
        super().save(*args,**kwargs)

        if self.ledger and self.ledger.due_amount() <= 0:
            self.ledger.is_settled = True
            self.ledger.save()


    def __str__(self):
        return f"{self.tenant} | ₹{self.amount_paid}"