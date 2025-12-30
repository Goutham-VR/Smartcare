from django.shortcuts import render,redirect
from Admin.models import *
from User.models import*

def District(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    dis=tbl_district.objects.all()
    if request.method=="POST":
        district=request.POST.get('txtdstrct')
        tbl_district.objects.create(
            district_name=district  
        )
        return redirect('Admin:District')
    else:
        return render(request,'Admin/District.html',{'district':dis})

def deletedistrict(request, id):
    tbl_district.objects.get(id=id).delete()
    return redirect("Admin:District")

def editdistrict(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    dist=tbl_district.objects.get(id=id)
    if request.method=="POST":
        dist.district_name=request.POST.get("txtdstrct")
        dist.save()
        return redirect("Admin:District")
    else:
        return render(request,"Admin/District.html",{"dist":dist})

def AdminRegistration(request):
    admin=tbl_admin.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        mail=request.POST.get('txtmail')
        pwd=request.POST.get('txtpwd')
        tbl_admin.objects.create(
            admin_name=name,admin_email=mail,admin_password=pwd
        )
        return redirect('Admin:AdminRegistration')
    else:
        return render(request,'Admin/AdminRegistration.html',{'Admin':admin})

def deleteadmin(request,id):
    tbl_admin.objects.get(id=id).delete()
    return redirect('Admin:AdminRegistration')

def editadmin(request,id):
    admins=tbl_admin.objects.get(id=id)
    if request.method=="POST":
        admins.admin_name=request.POST.get("txtname")
        admins.admin_email=request.POST.get("txtmail")
        admins.admin_password=request.POST.get("txtpwd")
        admins.save()
        return redirect('Admin:AdminRegistration')
    else:
        return render(request,'Admin/AdminRegistration.html',{'admins':admins})


def Category(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    category=tbl_category.objects.all()
    if request.method=="POST":
        cat=request.POST.get('txtcat')
        tbl_category.objects.create(
                category_name=cat
        )
        return redirect('Admin:Category')
    else:
        return render(request,'Admin/Category.html',{'Category':category})
    
def deletecategory(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_category.objects.get(id=id).delete()
    return redirect("Admin:Category")

def editcategory(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    cate=tbl_category.objects.get(id=id)
    if request.method=="POST":
        cate.category_name=request.POST.get("txtcat")
        cate.save()
        return redirect("Admin:Category")
    else:
        return render(request,'Admin/Category.html',{'cate':cate})

def deletebrand(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_brand.objects.get(id=id).delete()
    return redirect("Admin:Brand")

def editbrand(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    brands=tbl_brand.objects.get(id=id)
    if request.method=="POST":
        brands.brand_name=request.POST.get("txtbrand")
        brands.save()
        return redirect("Admin:Brand")
    else:
        return render(request,'Admin/Brand.html',{'brands':brands})

def Place(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    district=tbl_district.objects.all()
    place = tbl_place.objects.all()
    if request.method=="POST":
        dist=tbl_district.objects.get(id=request.POST.get('ddldst'))
        tbl_place.objects.create(district=dist,place_name=request.POST.get('txtplc'))
        return redirect('Admin:Place')
    else:
        return render(request,'Admin/Place.html',{"district":district,"place":place})
        
def deleteplace(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_place.objects.get(id=id).delete()
    return redirect("Admin:Place")

def editplace(request,id):
     if 'aid' not in request.session:
        return redirect('Guest:Login')
     district=tbl_district.objects.all()
     places=tbl_place.objects.get(id=id)
     if request.method=="POST":
        places.district=tbl_district.objects.get(id=request.POST.get('ddldst'))
        places.place_name=request.POST.get("txtplc")
        places.save()
        return redirect("Admin:Place")
     else:
        return render(request,'Admin/Place.html',{'district':district,'places':places})

def AddDoctor(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    if request.method=="POST":
        name=request.POST.get('txtname')
        mail=request.POST.get('txtmail')
        pwd=request.POST.get('txtpwd')
        qual=request.POST.get('txtqul')
        photo=request.FILES.get('photo')
        proof=request.FILES.get('proof')
        tbl_adddoctor.objects.create(doctor_name=name,
                                     doctor_email=mail,
                                     doctor_pass=pwd,
                                     doctor_qual=qual,
                                     doctor_photo=photo,
                                     doctor_proof=proof)
        return render(request,'Admin/AddDoctor.html',{'msg':"New Doctor Registered"})
    else:
        return render(request,'Admin/AddDoctor.html')

def viewdoctor(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    doctor=tbl_adddoctor.objects.all()
    return render(request,'Admin/ViewDoctor.html',{'doctor':doctor})

def deletedoctor(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_adddoctor.objects.get(id=id).delete()
    return redirect("Admin:viewdoctor")

def AddLab(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    if request.method=="POST":
        name=request.POST.get('txtname')
        mail=request.POST.get('txtmail')
        pwd=request.POST.get('txtpwd')
        tbl_addlab.objects.create(
            lab_name=name,lab_email=mail,lab_pass=pwd
        )
        return redirect('Admin:AddLab')
    else:
        return render(request,'Admin/AddLab.html')

def viewlab(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    data=tbl_addlab.objects.all()
    return render(request,'Admin/ViewLab.html',{'lab':data})

def deletelab(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_addlab.objects.get(id=id).delete()
    return redirect("Admin:viewlab")

def ViewComplaint(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    com=tbl_complaints.objects.all()
    return render(request,'Admin/ViewComplaint.html',{'Complaint':com})

def Reply(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    cmp=tbl_complaints.objects.get(id=id)
    if request.method=="POST":
        cmp.complaint_reply=request.POST.get('txtrply')
        cmp.complaint_status=1
        cmp.save()
        return redirect('Admin:ViewComplaint')
    else:
        return render(request,'Admin/Reply.html')
    
def RepliedComplaint(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    cmp=tbl_complaints.objects.filter(complaint_status=1)
    return render(request,'Admin/RepliedComplaint.html',{"complaint":cmp})
    

def homepage(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"Admin/Homepage.html")

def viewbooking(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    view=tbl_booking.objects.filter(booking_status=0)
    paidbooking=tbl_booking.objects.filter(booking_status=4)
    if request.method=='POST':
        return redirect("Admin:viewbooking")
    else:
        return render(request,'Admin/Viewbooking.html',{"view":view,"pdb":paidbooking})

def paid(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    book=tbl_booking.objects.get(id=id)
    book.booking_status=1
    book.save()
    return redirect("Admin:viewbooking")

def logout(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    del request.session["aid"]
    return redirect("Guest:Login")
    




