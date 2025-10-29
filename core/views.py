from django.shortcuts import render,redirect
from django.contrib.auth.hashers import make_password
from .models import User
from django.contrib.auth import get_user_model,authenticate,login
from datetime import datetime



# Create your views here.
user_data = get_user_model()
def login_(request):
     if request.method == "POST":         
        email  = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(username=email,password=password)
        print(user)
       # user1= user_data.objects.get(username=email)
        
        error = {"message":"user not found"}
        dat={"name":"vivek"}
        print(dat)
       

        if user is not None:
            request.session["email"]=email
            user.login = datetime.today()
            user.save()
            
            user.last = datetime.today()
            user.save()
            print(user.is_staff)
            if user.is_staff == True:
                
                login(request,user)
                return redirect("../dashboard")
            else:
                request.session["name"]=email
                dat1 = user_data.objects.get(username=email)
                print(dat1.is_logout)
                dat1.is_logout=1
                dat1.save()
                login(request,user)
                return render(request,"pages/index.html",dat,status=200)

        else:
            return render(request,"pages/login.html",error)
     return render(request,"pages/login.html")


def register(request):
     if request.method == "POST":
        email  = request.POST.get("email")
        password = request.POST.get("password")
        cpassword = request.POST.get("cpassword")
        number = request.POST.get("number")
        data = user_data.objects.values_list("number")
        data = list(data)
        data1 = user_data.objects.values_list("username")
        data1 = list(data1)
        ph = []
        mail = []
        li = [ph.append(j) for i in data for j in i]
        li1 = [mail.append(j) for i in data1 for j in i]
        error1 = {"message1":"phone number already exists","message2":"email is already exists"}
        error2 = {"message3":"email is already exists"}
        error3 = {"message4":"phone number is already exists"}
        error4 = {"message5":"password not matched"}
        success = {"success":"Registered Sucessfully"}
        if password==cpassword:
            password = make_password(password)
            if number not in ph and email not in mail:
                data = User(username=email,number=number,password=password)
                data.save()
                return render(request,"pages/login.html",success,status=200)
            else:
                if number in ph and email in mail:
                    return render(request,"pages/register.html",error1,status=401)  
                elif email in mail:         
                    return render(request,"pages/register.html",error2,status=401)  
                else:
                    return render(request,"pages/register.html",error3,status=401) 
        else:
            return render(request,"pages/register.html",error4)
     return render(request,"pages/register.html")


def forgot(request):
    if request.method=="POST":
        email1 = request.POST.get("email")
        print(email1)
        return render(request,"pages/otp.html")
    return render(request,"pages/forgot.html")

def otp(request):
    if request.method=="POST":
        email1 = request.POST.get("otp")
        print(email1)
        return render(request,"pages/newpassword.html")

    return render(request,"pages/otp.html")

def newpassword(request):

    if request.method == "POST":
        email = request.POST.get("password")
        rpassword = request.POST.get("rpassword")
        print(email)
        if email==rpassword:
            return render(request,"pages/login.html")
        else:
             return render(request,"pages/newpassword.html")
    return render(request,"pages/newpassword.html")

def dashboard(request):
    print("hell")
    data = user_data.objects.all()
    usernames = []
    active =[]
    print(usernames)
    print(active)
    for i in data:
        active.append(i.is_logout)
        usernames.append(i.username)

    print(usernames)
    print(active)
    data1 = {"total_users":len(usernames),"total_active" :active.count("1"),"total_inactive":active.count("0")}
    return render(request,"pages/dashboard.html",data1)

def logout(request):
    print("hello")
    a = request.session.get('name')
    print(a)
    dat = user_data.objects.get(username=a)
    print(dat.is_active)
    dat.is_logout=0
    dat.save()
    print(dat.is_active)
    del a
    return redirect("../login")

def dashboard_(request):
    data = user_data.objects.all()
    usernames = []
 
    return render(request,"pages/dashboard1.html",{"data":data})
