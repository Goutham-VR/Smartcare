from django.db import models
from Admin.models import * 
class tbl_newuser(models.Model):
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_name=models.CharField(max_length=50)
    user_gen=models.CharField(max_length=50)
    user_con=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)
    user_addr=models.CharField(max_length=50)
    user_photo=models.FileField(upload_to="Assets/User/Photo/")
    user_proof=models.FileField(upload_to="Assets/User/Proof/")
    



