from django.shortcuts import render,redirect 
from Admin.models import *
from User.models import *
from Doctor.models import *

def homepage(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    data=tbl_adddoctor.objects.all()
    return render(request,"Doctor/Homepage.html",{'data':data})

def myprofile(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctor=tbl_adddoctor.objects.get(id=request.session["did"])
    return render(request,'Doctor/Myprofile.html',{"doctor":doctor})

def editprofile(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctor=tbl_adddoctor.objects.get(id=request.session["did"])
    if request.method=="POST":
        doctor.d_name=request.POST.get("txtname")
        doctor.d_email=request.POST.get("txtmail")
        doctor.d_qual=request.POST.get("txtqual")
        doctor.save()
        return redirect("Doctor:myprofile")
    else:
        return render(request,'Doctor/Editprofile.html',{"doctor":doctor})

def changepassword(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctor=tbl_adddoctor.objects.get(id=request.session["did"])
    dbpassword=doctor.doctor_pass
    if request.method=='POST':
        old=request.POST.get('txt_old')
        new=request.POST.get('txt_new')
        cpassword=request.POST.get('txt_confirm')
        if dbpassword==old:
            if new==cpassword:
                if new==dbpassword:
                    msg="Password Already Used"
                    return render(request,'Doctor/Changepassword.html',{'msg':msg})
                else:
                    doctor.doctor_pass=new
                    doctor.save()
                    msg="Password Updated"
                    return render(request,'Doctor/Changepassword.html',{'msg':msg})
            else:
                msg="Password Does Not Match"
                return render(request,'Doctor/Changepassword.html',{'msg':msg})
        else:
            msg="Incorrect Current Password"
            return render(request,'Doctor/Changepassword.html',{'msg':msg})
    else:
        return render(request,'Doctor/Changepassword.html')
        

def viewbooking(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    view=tbl_booking.objects.filter(doctor=request.session["did"])
    if request.method=='POST':
        return redirect("Doctor:viewbooking")
    else:
        return render(request,'Doctor/Viewbooking.html',{"view":view})
    
def accept(request,id):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    data=tbl_booking.objects.get(id=id)
    data.booking_status=1
    data.save()
    return redirect("Doctor:viewbooking")

def reject(request,id):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    data=tbl_booking.objects.get(id=id)
    data.booking_status=2
    data.save()
    return redirect("Doctor:viewbooking")

def viewreport(request,id):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    biikid=tbl_booking.objects.get(id=id)
    test=tbl_test.objects.get(book=biikid)
    if request.method=='POST':
        return redirect("Doctor:viewreport")
    else:
        return render(request,'Doctor/Viewreport.html',{"data":test})

def addprescription(request, pid):
    if 'did' not in request.session:
        return redirect('Guest:Login')

    try:
        doc = tbl_booking.objects.get(id=pid)  # Ensure pid exists
    except tbl_booking.DoesNotExist:
        return redirect('Doctor:viewbooking')  # Redirect if pid is invalid

    pres = tbl_prescription.objects.filter(book=doc)  # Filter prescriptions for this booking
    biikid=tbl_booking.objects.get(id=pid)
    test=tbl_test.objects.get(book=biikid)
    if request.method == "POST":
        presc = request.POST.get('txtpresc')
        tbl_prescription.objects.create(
            prescription_details=presc,
            book=doc
        )
        biikid.booking_status=5 #add prescription
        biikid.save()
        return redirect('Doctor:viewbooking')

    return render(request, 'Doctor/Addprescription.html', {"prescription": pres, "pid": pid,"test":test})

def test(request,tid):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doc=tbl_booking.objects.get(id=tid)
    test=tbl_test.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        details=request.POST.get('txtdetail')
        tbl_test.objects.create(
            test_name=name,
            test_details=details,
            book=doc
        )
        doc.booking_status=3 #send for test
        doc.save()
        return redirect('Doctor:viewbooking')
    else:
        return render(request,'Doctor/Test.html',{"test":test})

   
def logout(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    del request.session["did"]
    return redirect("Guest:Login")




