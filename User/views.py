from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from User.models import *
from Doctor.models import *


from django.http import JsonResponse
from django.shortcuts import render, redirect
from .models import tbl_adddoctor


# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# from tensorflow.keras.utils import load_img
# from keras_preprocessing.image import img_to_array
# from keras.models import load_model
# import numpy as np

def homepage(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    data=tbl_adddoctor.objects.all()
    return render(request,"User/Homepage.html",{'data':data})

def myprofile(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    user=tbl_newuser.objects.get(id=request.session["uid"])
    return render(request,'User/Myprofile.html',{"user":user})
   
def editprofile(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    user=tbl_newuser.objects.get(id=request.session["uid"])
    if request.method=="POST":
        user.user_name=request.POST.get("txtname")
        user.user_email=request.POST.get("txtemail")
        user.user_con=request.POST.get("txtcnt")
        user.user_addr=request.POST.get("txtaddress")
        user.save()
        return redirect("User:myprofile")
    else:
        return render(request,'User/Editprofile.html',{"user":user})

def changepassword(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    user=tbl_newuser.objects.get(id=request.session["uid"])
    dbpassword=user.user_password
    if request.method=='POST':
        old=request.POST.get('txt_old')
        new=request.POST.get('txt_new')
        cpassword=request.POST.get('txt_confirm')
        if dbpassword==old:
            if new==cpassword:
                if new==dbpassword:
                    msg="Password Already Used"
                    return render(request,'User/Changepassword.html',{'msg':msg})
                else:
                    user.user_password=new
                    user.save()
                    msg="Password Updated"
                    return render(request,'User/Changepassword.html',{'msg':msg})
            else:
                msg="Password Does Not Match"
                return render(request,'User/Changepassword.html',{'msg':msg})
        else:
            msg="Incorrect Current Password"
            return render(request,'User/Changepassword.html',{'msg':msg})
    else:
        return render(request,'User/Changepassword.html')
    
#-------------------------------------------------------------------------------------------------------


def viewdoctor(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    doctors = tbl_adddoctor.objects.all()
    return render(request, 'User/Viewdoctor.html', {'doctors': doctors})

def search_doctor(request):
    doctors = tbl_adddoctor.objects.filter(doctor_name__istartswith=request.GET.get('doctorname'))
    return render(request, 'User/AjaxDoctor.html', {'doctors': doctors})

    
from django.shortcuts import render, redirect, get_object_or_404
from .models import tbl_district, tbl_newuser, tbl_adddoctor, tbl_place, tbl_booking

def bookdoctor(request, bid):
    if 'uid' not in request.session:
        return redirect('Guest:Login')

    disdata = tbl_district.objects.all()
    user = get_object_or_404(tbl_newuser, id=request.session['uid'])
    doc = get_object_or_404(tbl_adddoctor, id=bid)  # Ensures the doctor exists

    if request.method == 'POST':
        bookingtodate = request.POST.get('date')
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        address = request.POST.get('address')
        email = request.POST.get('email')
        contact = request.POST.get('mobile')
        placeid = get_object_or_404(tbl_place, id=request.POST.get('selplace'))

        tbl_booking.objects.create(
            doctor=doc,
            user=user,
            booking_todate=bookingtodate,
            booking_name=name,
            booking_age=age,
            booking_gender=gender,
            booking_address=address,
            booking_email=email,
            booking_contact=contact,
            place=placeid
        )

        return render(request, 'User/Bookdoctor.html', {'msg': "Booking Added", 'doctor': doc})
    
    return render(request, 'User/Bookdoctor.html', {'dis': disdata, 'doctor': doc})


def mybooking(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    view=tbl_booking.objects.filter(user=request.session['uid'])
    if request.method=='POST':
        return redirect("User:mybooking")
    else:
        return render(request,'User/Mybooking.html',{"mybooking":view})

def viewprescription(request,id):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    view=tbl_prescription.objects.filter(book=id)
    if request.method=='POST':
        return redirect('User:viewprescription')
    return render(request,'User/Viewprescription.html',{"view":view})

def complaint(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    user=tbl_newuser.objects.get(id=request.session['uid'])
    complaintcount=tbl_complaints.objects.filter(user=request.session['uid']).count()
    complaint=tbl_complaints.objects.filter(user=request.session['uid'])
    if request.method=='POST':
        title=request.POST.get('txttle')
        name=request.POST.get('txtcmplnt')
        tbl_complaints.objects.create(user=user,complaint_title=title,complaint_content=name)
        return redirect('User:complaint')
    else:
        return render(request, 'User/Complaint.html',{'complaint':complaint,'count':complaintcount})

def delbook(request,id):
    tbl_booking.objects.get(id=id).delete()
    return redirect('User:mybooking')

def viewreport(request,id):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    biikid=tbl_booking.objects.get(id=id)
    test=tbl_test.objects.get(book=biikid)
    if request.method=='POST':
        return redirect("Doctor:viewreport")
    else:
        return render(request,'Doctor/Viewreport.html',{"data":test})

def logout(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    del request.session["uid"]
    return redirect("Guest:Login")

# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# from tensorflow.keras.utils import load_img
# from keras_preprocessing.image import img_to_array
# from keras.models import load_model
# import numpy as np

# Load the pre-trained model
# Model_Path = 'Assets/Model/pneu_cnn_model.h5'
# model = load_model(Model_Path)

# def pneumoniaai(request):
#     if request.method == 'POST':

#             imagefile = request.FILES['imagefile']
#             fs = FileSystemStorage(location='static/') 
#             filename = fs.save(imagefile.name, imagefile)
#             image_path = fs.url(filename)
            

#             img = load_img('static/' + filename, target_size=(500, 500), color_mode='grayscale')
#             x = img_to_array(img)
#             x = x / 255.0
#             x = np.expand_dims(x, axis=0)
            

#             classes = model.predict(x)
#             result1 = classes[0][0]
#             result2 = 'Negative'
#             if result1 >= 0.5:
#                 result2 = 'Positive'
            
#             classification = '%s (%.2f%%)' % (result2, result1 * 100)
            

#             context = {
#                 'prediction': classification,
#                 'imagePath': image_path
#             }
#             return render(request, 'User/AI.html', context)
#     else:
#         return render(request, 'User/AI.html')







