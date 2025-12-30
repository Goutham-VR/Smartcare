from django.db import models
from Guest.models import*
from Admin.models import *

 #Create your models here.
class tbl_booking(models.Model):
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    doctor=models.ForeignKey(tbl_adddoctor,on_delete=models.CASCADE)
    booking_status=models.IntegerField(default=0)
    booking_date=models.DateField(auto_now_add=True)
    booking_todate=models.DateField()
    booking_name=models.CharField(max_length=50)
    booking_age=models.CharField(max_length=50)
    booking_gender=models.CharField(max_length=50)
    booking_address=models.CharField(max_length=50)
    booking_email=models.CharField(max_length=50)
    booking_contact=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

class tbl_complaints(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    complaint_status=models.IntegerField(default=0)
    complaint_reply=models.CharField(max_length=50)
    