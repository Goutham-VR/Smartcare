from django.shortcuts import render,redirect
from Guest.models import tbl_addlab
from User.models import*
from Doctor.models import*

from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from tensorflow.keras.utils import load_img
from keras_preprocessing.image import img_to_array
from keras.models import load_model
import numpy as np
# import pillow

# Create your views here.
def homepage(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    
    data=tbl_adddoctor.objects.all()
    return render(request,"Lab/Homepage.html",{"data":data})

def myprofile(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    lab=tbl_addlab.objects.get(id=request.session["lid"])
    return render(request,'Lab/Myprofile.html',{"lab":lab})

def editprofile(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    
    lab=tbl_addlab.objects.get(id=request.session["lid"])
    if request.method=="POST":
        lab.l_name=request.POST.get("txtname")
        lab.l_email=request.POST.get("txtmail")
        lab.save()
        return render(request, 'Lab/Editprofile.html',{'msg':"Updated"})
    else:
        return render(request,'Lab/Editprofile.html',{"lab":lab})
    
def changepassword(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    
    lab=tbl_addlab.objects.get(id=request.session["lid"])
    dbpassword=lab.lab_pass
    if request.method=='POST':
        old=request.POST.get('txt_old')
        new=request.POST.get('txt_new')
        cpassword=request.POST.get('txt_confirm')
        if dbpassword==old:
            if new==cpassword:
                if new==dbpassword:
                    msg="Password Already Used"
                    return render(request,'Lab/Changepassword.html',{'msg':msg})
                else:
                    lab.lab_pass=new
                    lab.save()
                    msg="Password Updated"
                    return render(request,'Lab/Changepassword.html',{'msg':msg})
            else:
                msg="Password Does Not Match"
                return render(request,'Lab/Changepassword.html',{'msg':msg})
        else:
            msg="Incorrect Current Password"
            return render(request,'Lab/Changepassword.html',{'msg':msg})
    else:
        return render(request,'Lab/Changepassword.html')
    
def viewtests(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    
    view=tbl_test.objects.all()
    if request.method=='POST':
        return redirect("Lab:viewbooking")
    else:
        return render(request,'Lab/ViewTests.html',{"view":view})
    


# Load the pre-trained model
Model_Path = 'Assets/Model/pneu_cnn_model.h5'
# Model_Path = 'Assets/Model/modelpnu.hdf5'
model = load_model(Model_Path)

def pneumoniaai(request,id):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    
    testdata=tbl_test.objects.get(id=id)
    bookid=testdata.book.id
    bookdata=tbl_booking.objects.get(id=bookid)
    print(bookdata)
    if request.method == 'POST':

            imagefile = request.FILES['imagefile']
            fs = FileSystemStorage(location='static/') 
            filename = fs.save(imagefile.name, imagefile)
            image_path = fs.url(filename)
            

            img = load_img('static/' + filename, target_size=(500, 500), color_mode='grayscale')
            x = img_to_array(img)
            x = x / 255.0
            x = np.expand_dims(x, axis=0)
            

            classes = model.predict(x)
            result1 = classes[0][0]
            result2 = 'Negative'
            if result1 >= 0.5:
                result2 = 'Positive'
            
            classification = '%s (%.2f%%)' % (result2, result1 * 100)
            

            context = {
                'prediction': classification,
                'imagePath': image_path
            }
            testdata.test_results=classification
            testdata.test_status=1 #test comp sts
            testdata.save()

            bookdata.booking_status=4 #if 3 test completed add prescription
            bookdata.save()
            return render(request, 'Lab/AI.html', context)
    else:
        return render(request, 'Lab/AI.html')


def logout(request):
    if 'lid' not in request.session:
        return redirect('Guest:Login')
    del request.session["lid"]
    return redirect("Guest:Login")




