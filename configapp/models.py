from django.db import models

from django.db import models
class orders(models.Model):
    order_address=models.CharField(max_length=30)
    order_distance=models.CharField(max_length=20)
    price=models.CharField(max_length=25)
    def __str__(self):
        return self.order_address

class drivers(models.Model):
    driver_id=models.CharField(max_length=20)
    order=models.ForeignKey(orders,on_delete=models.CASCADE)
    plate_number=models.CharField(max_length=15)
    rate=models.CharField(max_length=12)
    eta=models.IntegerField()
    def __str__(self):
        return self.driver_id

class client(models.Model):
    client_id=models.CharField(max_length=12)
    id_client=models.ForeignKey(drivers,on_delete=models.CASCADE)
    client_adress=models.CharField(max_length=30)
    client_phone=models.IntegerField()

    def __str__(self):
        return self.client_id

class comments(models.Model):
    comment_id=models.CharField(max_length=20)
    id_comment=models.ForeignKey(client,on_delete=models.CASCADE)
    comment_text=models.TextField()
    extra_info=models.CharField(max_length=20)
    def __str__(self):
        return self.comment_id




# Create your models here.
