from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *

def Index(request):
    data=tbl_adddoctor.objects.all()
    return render(request,'Guest/index.html',{"data":data})

def NewUser(request): 
    district=tbl_district.objects.all()
    #user=tbl_newuser.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        gen=request.POST.get('Gender')
        cntct=request.POST.get('txtcnt')
        mail=request.POST.get('txtemail')
        pwd=request.POST.get('txtpwd')
        addr=request.POST.get('txtaddress')
        places=tbl_place.objects.get(id=request.POST.get("ddlplc"))
        photo=request.FILES.get("photo")
        proof=request.FILES.get("proof")
        tbl_newuser.objects.create(
            user_name=name,user_gen=gen,user_con=cntct,user_email=mail,user_password=pwd,user_addr=addr,user_photo=photo,user_proof=proof,place=places
        )
        return redirect('Guest:Index')
    else:
        return render(request,'Guest/NewUser.html',{'district':district})

def ajaxplace(request):
    place=tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,"Guest/Ajaxplace.html",{"place":place})

def Login(request):
    if request.method=="POST":
        mail=request.POST.get('txtEmail')
        password=request.POST.get('pwd')
        usercount=tbl_newuser.objects.filter(user_email=mail,user_password=password).count()
        admincount=tbl_admin.objects.filter(admin_email=mail,admin_password=password).count()
        doctorcount=tbl_adddoctor.objects.filter(doctor_email=mail,doctor_pass=password).count()
        labcount=tbl_addlab.objects.filter(lab_email=mail,lab_pass=password).count()
        if usercount > 0:
            user=tbl_newuser.objects.get(user_email=mail,user_password=password)
            request.session["uid"]=user.id
            return redirect("User:homepage")
        elif admincount > 0:
            admin=tbl_admin.objects.get(admin_email=mail,admin_password=password)
            request.session["aid"]=admin.id
            return redirect("Admin:homepage")
        elif doctorcount > 0:
            doctor=tbl_adddoctor.objects.get(doctor_email=mail,doctor_pass=password)
            request.session["did"]=doctor.id
            return redirect("Doctor:homepage")
        elif labcount > 0:
            lab=tbl_addlab.objects.get(lab_email=mail,lab_pass=password)
            request.session["lid"]=lab.id
            return redirect("Lab:homepage")
        else:
            return render(request,'Guest:Login',{"msg":"Invalid Email or Password"})
    else:
        return render(request,'Guest/Login.html')




