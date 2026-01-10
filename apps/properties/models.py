from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
# Create your models here.

class PGProperty(models.Model):
    PG_TYPE_CHOICE = (
        ('GENTS','Gents'),
        ('LADIES','Ladies'),
        ('COLIVE','Colive'),
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pgs')
    name=models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    pg_type = models.CharField(
        max_length=10,
        choices=PG_TYPE_CHOICE,
        default='GENTS'
        )
    rent_cycle = models.CharField(
        max_length=10,
        choices=(('MONTHLY','Monthly'),('DAILY','Daily')),
        default='MONTHLY')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "PG Property"
        verbose_name_plural = "PG Properties"

    def __str__(self):
        return self.name
class Room(models.Model):
    pg = models.ForeignKey(PGProperty,on_delete=models.CASCADE,related_name='rooms')
    room_number = models.CharField(max_length=20)
    capacity = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together  = ('pg','room_number')
    
    def __str__(self):
        return f"{self.pg.name} - Room {self.room_number}"
    
class Bed(models.Model):
    BED_STATUS_CHOICE =(
        ('VACANT','Vacant'),
        ('OCCUPIED','Occupied'),
        ('BLOCKED','Blocked')
    )
    room = models.ForeignKey(Room,on_delete=models.CASCADE,related_name='beds')
    bed_code = models.CharField(max_length=20)
    status = models.CharField(max_length=10,choices=BED_STATUS_CHOICE,default='VACANT')

    def clean(self):
        """
        prevents creating more beds than room capacity
        """
        if not self.pk:
            existing_beds = Bed.objects.filter(room=self.room).count()
            if existing_beds >= self.room.capacity:
                raise ValidationError(
                    f" Cannot add more than {self.room.capacity} beds to this room"
                )
            
    def save(self,*args,**kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
    

    def __str__(self):
        return f"{self.room} - {self.bed_code}"
