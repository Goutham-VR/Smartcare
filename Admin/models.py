from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)

class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=50,null=True)
    admin_email=models.CharField(max_length=50)
    admin_password=models.CharField(max_length=50)

class tbl_category(models.Model):
    category_name=models.CharField(max_length=50)

class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=50)

class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    district = models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_adddoctor(models.Model):
    doctor_name=models.CharField(max_length=50)
    doctor_email=models.CharField(max_length=50)
    doctor_pass=models.CharField(max_length=50)
    doctor_qual=models.CharField(max_length=50)
    doctor_photo=models.FileField(upload_to="Assets/Doctor/Photo")
    doctor_proof=models.FileField(upload_to="Assets/Doctor/Proof")

class tbl_addlab(models.Model):
    lab_name=models.CharField(max_length=50)
    lab_email=models.CharField(max_length=50)
    lab_pass=models.CharField(max_length=50)





