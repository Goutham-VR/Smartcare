from django.shortcuts import render

def Sum(request):
    if request.method=="POST":
        num1=int(request.POST.get('txtnum'))
        num2=int(request.POST.get('txtnum2'))
        num3=int(request.POST.get('txtnum3'))
        Result=num1+num2+num3
        return render(request,'Basic/Sum.html',{'sum':Result})
    else:
        return render(request,'Basic/Sum.html')

def large(request):
    if request.method=="POST":
        n1=int(request.POST.get('txtn'))
        n2=int(request.POST.get('txtn2'))
        if(n1>n2):
            large=n1
            return render(request,'Basic/large.html',{'Large':large})
        else:
            large=n2
            return render(request,'Basic/large.html',{'Large':large})
    else:
        return render(request,'Basic/large.html')

def salary(request):
    if request.method=="POST":
        fname=request.POST.get('txtfst')
        lname=request.POST.get('txtlst')
        gender=request.POST.get('Gender')
        marital=request.POST.get('Marital')
        dept=request.POST.get('ddldpt')
        sal=int(request.POST.get('txtsal'))
        if(gender=="Male"):
            if(marital=="Single"):
                name='Mr '+ fname + " "+ lname
            else:
                name='Mr  '+fname+ " "+lname
        else:
           if(marital=="Single"):
                name='Ms '+fname+ " "+lname
           else:
                name='Mrs '+fname+ " "+lname
        if(sal>=10000):
            TA=0.4*sal
            DA=0.35*sal
            HRA=0.3*sal
            LIC=0.25*sal
            PF=0.2*sal
        elif(sal>=5000 & sal<10000):
            TA=0.35*sal
            DA=0.3*sal
            HRA=0.25*sal
            LIC=0.2*sal
            PF=0.15*sal
        elif(sal<5000):
            TA=0.3*sal
            DA=0.25*sal
            HRA=0.2*sal
            LIC=0.15*sal
            PF=0.1*sal
        ded=LIC+PF
        net=sal+TA+DA+HRA-(LIC+PF)
        return render(request,'Basic/salary.html',{'Name':name,'Gender':gender,'Marital':marital,'Department':dept,'Salary':sal,'ta':TA,'da':DA,'hra':HRA,'lic':LIC,'pf':PF,'DED':ded,'NET':net})
    else:
        return render(request,'Basic/salary.html')

def marklist(request):
    if request.method=="POST":
        fname=request.POST.get('txtfname')
        lname=request.POST.get('txtlname')
        email=request.POST.get('txtmail')
        contact=request.POST.get('phone')
        dept=request.POST.get('ddldpt')
        course=request.POST.get('ddlcrse')
        mark1=int(request.POST.get('txtmrk1'))
        mark2=int(request.POST.get('txtmrk2'))
        mark3=int(request.POST.get('txtmrk3'))
        total=mark1+mark2+mark3
        name=fname+" "+lname
        percentage=(total/300)*100
        if(percentage>90):
            grade="S"
        elif(percentage>80):
            grade="A"
        elif(percentage>70):
            grade="B"
        elif(percentage>60):
            grade="C"
        elif(percentage>50):
            grade="D"
        elif(percentage>40):
            grade="E"
        else:
            grade="F"
       
        return render(request,'Basic/marklist.html',{'Name':name,'Email':email,'Contact':contact,'Dept':dept,'Course':course,'Total':total,'Grade':grade})
    else:
         return render(request,'Basic/marklist.html')




