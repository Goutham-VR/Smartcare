from django.db import models 
from User.models import*

class tbl_prescription(models.Model):
    book=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)
    prescription_details=models.CharField(max_length=50)
    prescription_date=models.DateField(auto_now_add=True)

class tbl_test(models.Model):
    test_name=models.CharField(max_length=50)
    test_details=models.CharField(max_length=50)
    test_date=models.DateField(auto_now_add=True)
    test_results=models.CharField(max_length=50)
    test_status=models.IntegerField(default=0)
    book=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)
