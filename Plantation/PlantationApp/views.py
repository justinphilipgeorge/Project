from imaplib import _Authenticator
import random
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password
from django.contrib.auth import logout
from PlantationApp.models import login,user_register,state,district,plantation,category,product,order,gallery,events,complaint,tender,tender_quote,tourist_requests,employee,dealer
from django.core.files.storage import FileSystemStorage
from django.conf import settings
import os
# Create your views here.
def index(request):
    return render(request,'index.html')
def sign_in_process(request):
    u=request.POST.get("username")
    p=request.POST.get("password")
    obj=authenticate(username=u,password=p)
    if obj is not None:
        if obj.is_superuser == 1:
            request.session['suname'] = u
            request.session['slogid'] = obj.id
            return redirect('/admin_home/')
        else:
          messages.add_message(request, messages.INFO, 'Invalid User.')
          return redirect('/index/')
    else:
        newp=make_password(p,salt='mySalt')
        try:
            obj1=login.objects.get(username=u,password=newp)

            if obj1.Usertype=="Plantation":
                if(obj1.status=="Approved"):
                    request.session['suname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('/Plantation/')
                elif(obj1.status=="Not Approved"):
                  messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                  return redirect('/index/')
                else:
                  messages.add_message(request, messages.INFO, 'Invalid User.')
                  return redirect('/index/')
            elif  obj1.Usertype=="User":
                request.session['suname'] = u
                request.session['slogid'] = obj1.login_id
                return redirect('/Customer/')

            else:
                 messages.add_message(request, messages.INFO, 'Invalid User.')
                 return redirect('/index/')
        except login.DoesNotExist:
         messages.add_message(request, messages.INFO, 'Invalid User.')
         return redirect('/index/')
def admin_home(request):
    if 'suname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('/index/')
#User
def customer_action(request):
    tbl1=login()
    username=request.POST.get("username")
    tbl1.username=request.POST.get("username")
    password=make_password(request.POST.get("password"),salt='mySalt')
    tbl1.password=password
    tbl1.Usertype="User"
    tbl1.status="Approved"
    tbl1.save()
    obj=login.objects.get(username=username,password=password)

    u=user_register()
    u.login_id = obj.login_id
    u.Name=request.POST.get("Name")
    u.phone_number =request.POST.get("phone")
    u.Email=request.POST.get("Email")
    u.Address=request.POST.get("address")
    u.save()
    messages.add_message(request, messages.INFO, 'Registered successfully.')
    return redirect('/index/')
def Customer(request):

    if 'suname' in request.session:
        data=product.objects.filter(quantity__gt=0)
        return render(request,'Customer/index.html',{'data':data})
    else:
         return redirect('/index/')
def Plantation(request):
 if 'suname' in request.session:
    return render(request,'Plantation/index.html')
 else:
      return redirect('/index/')

def admin_home(request):
    if 'suname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('/index/')
def admin_logout(request):
    logout(request)
    return redirect('/index/')
def plantation_registration(request):
    data1 = state.objects.all()
    return render(request,'plantation_registration.html',{'data':data1})
def display_district(request):
    state_id = request.GET.get("state_id")
    try:

        dist = district.objects.filter(state_id = state_id)
    except Exception:
        data=[]
        data['error_message'] = 'error'
        return JsonResponse(data)
    return JsonResponse(list(dist.values('district_id', 'district')), safe = False)
def display_plantation(request):
    district_id = request.GET.get("district_id")
    try:

        dist = plantation.objects.filter(district_id = district_id)
    except Exception:
        data=[]
        data['error_message'] = 'error'
        return JsonResponse(data)
    return JsonResponse(list(dist.values('login_id', 'Name')), safe = False)
def check_username(request):
    username = request.GET.get("username")
    data = {
       'username_exists':      login.objects.filter(username=username).exists(),
        'error':"Username Already Exist"
    }
    if(data["username_exists"]==False):
        data["success"]="Available"

    return JsonResponse(data)
def save_plantation(request):
    tbl1=login()
    username=request.POST.get("username")
    tbl1.username=request.POST.get("username")
    password=make_password(request.POST.get("password"),salt='mySalt')
    tbl1.password=password
    tbl1.Usertype="Plantation"
    tbl1.status="Not Approved"
    tbl1.save()
    obj=login.objects.get(username=username,password=password)

    u=plantation()
    u.login_id = obj.login_id
    u.Name=request.POST.get("name")
    u.address =request.POST.get("address")
    u.ownername=request.POST.get("ownername")
    u.email=request.POST.get("email")
    u.phone_number=request.POST.get("phone_number")
    u.district_id=request.POST.get("district")
    u.place=request.POST.get("place")

    u.save()
    messages.add_message(request, messages.INFO, 'Registered successfully.')
    return redirect('/plantation_registration/')

def approve_plantation(request):
   if 'suname' in request.session:
        cursor=connection.cursor()
        cursor.execute("select p.*,s.state,d.district from  tbl_plantation as p inner join   tbl_district as d on p.district_id =d.district_id inner join tbl_state as s on d.state_id=s.state_id  where p.login_id in (select login_id from tbl_login where Usertype='Plantation' and status='Not Approved')")
        data=cursor.fetchall()
        return render(request,'Master/approve_plantation.html',{'data':data})
   else:
       return redirect('/index/')
def approve(request,id):
    if 'suname' in request.session:
        tbl=login.objects.get(login_id=id)
        tbl.status="Approved"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/approve_plantation/')
    else:
       return redirect('/index/')
def reject(request,id):
    if 'suname' in request.session:
        tbl=login.objects.get(login_id=id)
        tbl.status="Rejected"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Rejected successfully.')
        return redirect('/approve_plantation/')
    else:
        return redirect('/login')

def plantation_list(request):
   if 'suname' in request.session:
            cursor=connection.cursor()
            cursor.execute("select p.*,s.state,d.district from  tbl_plantation as p inner join   tbl_district as d on p.district_id =d.district_id inner join tbl_state as s on d.state_id=s.state_id  where p.login_id in (select login_id from tbl_login where Usertype='Plantation' and status='Approved')")
            data=cursor.fetchall()
            return render(request,'Master/approved_plantation.html',{'data':data})
   else:
        return redirect('/login')

def save_category(request):
    if 'suname' in request.session:
        id=request.session['slogid']
        tbl=category()
        tbl.category=request.POST.get("category")
        tbl.p_login_id=id
        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_category/')
    else:
        return redirect('/login')
def add_category(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    data=category.objects.filter(p_login_id=id)
    return render(request,'Plantation/category.html',{'data':data})
 else:
      return redirect('/index/')
def edit_category(request,id):
 if 'suname' in request.session:
    data=category.objects.get(category_id=id)
    return render(request,'Plantation/edit_category.html',{'data':data})
 else:
      return redirect('/index/')
def update_category(request,id):
 if 'suname' in request.session:
    tbl=category.objects.get(category_id=id)
    tbl.category=request.POST.get("category")
    tbl.save()
    messages.add_message(request, messages.INFO, 'Updated successfully.')
    return redirect('/add_category/')
 else:
      return redirect('/index/')
def delete_category(request,id):
 if 'suname' in request.session:
    tbl=category.objects.get(category_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/add_category/')
 else:
      return redirect('/index/')
#product
def save_product(request):
    if 'suname' in request.session:
        tbl=product()
        tbl.category_id=request.POST.get("category")
        tbl.product=request.POST.get("product")
        tbl.quantity=request.POST.get("quantity")
        tbl.price=request.POST.get("price")
        image=request.FILES['image']
        split_tup = os.path.splitext(image.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,image)
        url1=obj.url(file)
        tbl.image=url1

        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_product/')
    else:
        return redirect('/login')
def product_list(request):
    if 'suname' in request.session:
        id=request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select p.*,c.* from  tbl_product as p inner join   tbl_category as c on p.category_id =c.category_id  where c.p_login_id="+str(id))
        data=cursor.fetchall()

        return render(request,'Plantation/product_list.html',{'data':data})
    else:
       return redirect('/login')
def add_product(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    data=category.objects.filter(p_login_id=id)
    return render(request,'Plantation/product.html',{'data':data})
 else:
      return redirect('/index/')
def edit_product(request,id):
 if 'suname' in request.session:
    logid=request.session['slogid']
    data1=category.objects.filter(p_login_id=logid)
    data=product.objects.get(product_id=id)
    return render(request,'Plantation/edit_product.html',{'data':data,'data1':data1})
 else:
      return redirect('/index/')
def update_product(request,id):
 if 'suname' in request.session:
        tbl=product.objects.get(product_id=id)
        if len(request.FILES) != 0:

            image=request.FILES['image']
            split_tup = os.path.splitext(image.name)
            file_extension = split_tup[1]
            # folder path
            dir_path = settings.MEDIA_ROOT
            count = 0
            # Iterate directory
            for path in os.listdir(dir_path):
            # check if current path is a file
                if os.path.isfile(os.path.join(dir_path, path)):
                    count += 1
            filecount=count+1
            filename=str(filecount)+"."+file_extension
            obj=FileSystemStorage()
            file=obj.save(filename,image)
            url1=obj.url(file)
            tbl.image=url1
        tbl.category_id=request.POST.get("category")
        tbl.product=request.POST.get("product")
        tbl.quantity=request.POST.get("quantity")
        tbl.price=request.POST.get("price")
        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/product_list')
 else:
      return redirect('/index/')
def delete_product(request,id):
 if 'suname' in request.session:
    tbl=product.objects.get(product_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/product_list')
 else:
      return redirect('/index/')
def user_logout(request):
    logout(request)
    request.session.delete()
    return redirect('/index/')
def checkout(request):
     if 'suname' in request.session:
        logid=request.session['slogid']
        multilist=[]
        check_no1=random.randint(100,999999)
        for i in range(1,20):
            if(request.POST.get("item_id_"+str(i))):

                item_id=request.POST.get("item_id_"+str(i))
                tbl=product.objects.get(product_id=item_id)
                item_image=tbl.image
                item_name=tbl.product
                amount=request.POST.get("amount_"+str(i))
                quantity=request.POST.get("quantity_"+str(i))

                obj=order()
                obj.product_id=item_id
                obj.amount=int(amount)*int(quantity)
                obj.quantity=quantity
                obj.status='Not Paid'
                obj.user_login_id=logid
                obj.check_no_order=check_no1
                obj.save()

            #    // list=[item_name,quantity,amount,item_image,i,item_id]


        cursor=connection.cursor()
        cursor.execute("select p.*,c.* from  tbl_order as p inner join   tbl_product as c on p.product_id =c.product_id  where p.check_no_order="+str(check_no1))
        data=cursor.fetchall()
        return render(request,'Customer/checkout.html',{'data':data,'check_no1':check_no1})
     else:
      return redirect('/index/')
def order_list(request):
    if 'suname' in request.session:
        logid=request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select o.*,p.product,p.quantity,p.image,p.price,u.Name,u.phone_number,u.Email from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id inner join tbl_category as c on p.category_id=c.category_id inner join tbl_user_register as u  on o.user_login_id=u.login_id where  c.p_login_id="+str(logid)+" and status='Paid' order by  o.entry_date")
        data=cursor.fetchall()
        return render(request,'Plantation/order.html',{'data':data})
    else:
      return redirect('/index/')
def deliver(request,id):
    if 'suname' in request.session:
        tbl=order.objects.get(order_id=id)
        tbl.status="Delivered"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Delivered successfully.')
        return redirect('/order_list/')
    else:
       return redirect('/index/')
def deliverd_list(request):
    if 'suname' in request.session:
        logid=request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select o.*,p.product,p.quantity,p.image,p.price,u.Name,u.phone_number,u.Email from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id inner join tbl_category as c on p.category_id=c.category_id inner join tbl_user_register as u  on o.user_login_id=u.login_id where  c.p_login_id="+str(logid)+" and status='Delivered' order by  o.entry_date")
        data=cursor.fetchall()
        return render(request,'Plantation/deliverd_list.html',{'data':data})
    else:
      return redirect('/index/')
# ------------------------------------------------------

def save_gallery(request):
    if 'suname' in request.session:
        tbl=gallery()
        tbl.subject=request.POST.get("subject")
        image=request.FILES['image']
        split_tup = os.path.splitext(image.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,image)
        url1=obj.url(file)
        tbl.image=url1

        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_gallery')
    else:
        return redirect('/login')
def gallery_list(request):
    if 'suname' in request.session:

        data=gallery.objects.all()
        return render(request,'Master/gallery_list.html',{'data':data})
    else:
       return redirect('/login')
def add_gallery(request):
 if 'suname' in request.session:
    return render(request,'Master/gallery.html')
 else:
      return redirect('/index/')
def edit_gallery(request,id):
 if 'suname' in request.session:
    data=gallery.objects.get(gallery_id=id)
    return render(request,'Master/edit_gallery.html',{'data':data})
 else:
      return redirect('/index/')
def update_gallery(request,id):
 if 'suname' in request.session:
        tbl=gallery.objects.get(gallery_id=id)
        if len(request.FILES) != 0:

            image=request.FILES['image']
            split_tup = os.path.splitext(image.name)
            file_extension = split_tup[1]
            # folder path
            dir_path = settings.MEDIA_ROOT
            count = 0
            # Iterate directory
            for path in os.listdir(dir_path):
            # check if current path is a file
                if os.path.isfile(os.path.join(dir_path, path)):
                    count += 1
            filecount=count+1
            filename=str(filecount)+"."+file_extension
            obj=FileSystemStorage()
            file=obj.save(filename,image)
            url1=obj.url(file)
            tbl.image=url1
        tbl.subject=request.POST.get("subject")
        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/gallery_list')
 else:
      return redirect('/index/')
def delete_gallery(request,id):
 if 'suname' in request.session:
    tbl=gallery.objects.get(gallery_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/gallery_list')
 else:
      return redirect('/index/')


# ----------------- Events----------------------

# ------------------------------------------------------

def save_events(request):
    if 'suname' in request.session:
        tbl=events()
        tbl.subject=request.POST.get("subject")
        tbl.description=request.POST.get("description")
        image=request.FILES['image']
        split_tup = os.path.splitext(image.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,image)
        url1=obj.url(file)
        tbl.image=url1

        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_events')
    else:
        return redirect('/index/')
def events_list(request):
    if 'suname' in request.session:

        data=events.objects.all()
        return render(request,'Master/events_list.html',{'data':data})
    else:
       return redirect('/login')
def add_events(request):
 if 'suname' in request.session:
    return render(request,'Master/events.html')
 else:
      return redirect('/index/')
def edit_events(request,id):
 if 'suname' in request.session:
    data=events.objects.get(events_id=id)
    return render(request,'Master/edit_events.html',{'data':data})
 else:
      return redirect('/index/')
def update_events(request,id):
 if 'suname' in request.session:
        tbl=events.objects.get(events_id=id)
        if len(request.FILES) != 0:

            image=request.FILES['image']
            split_tup = os.path.splitext(image.name)
            file_extension = split_tup[1]
            # folder path
            dir_path = settings.MEDIA_ROOT
            count = 0
            # Iterate directory
            for path in os.listdir(dir_path):
            # check if current path is a file
                if os.path.isfile(os.path.join(dir_path, path)):
                    count += 1
            filecount=count+1
            filename=str(filecount)+"."+file_extension
            obj=FileSystemStorage()
            file=obj.save(filename,image)
            url1=obj.url(file)
            tbl.image=url1
        tbl.subject=request.POST.get("subject")
        tbl.description=request.POST.get("description")
        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/manage_events')
 else:
      return redirect('/index/')
def delete_event(request,id):
 if 'suname' in request.session:
    tbl=events.objects.get(events_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/manage_events')
 else:
      return redirect('/index/')
def order_details(request):
    if 'suname' in request.session:


        cursor=connection.cursor()
        cursor.execute("select o.*,p.product,p.quantity,p.image,p.price,u.Name,u.phone_number,u.Email,u.address,pl.* from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id inner join tbl_category as c on p.category_id=c.category_id inner join tbl_user_register as u  on o.user_login_id=u.login_id inner join tbl_plantation as pl on pl.login_id=c.p_login_id where status='Delivered' order by  o.entry_date")
        data=cursor.fetchall()
        return render(request,'Master/order_details.html',{'data':data})

    else:
       return redirect('/index/')
def plantations_product(request):
    if 'suname' in request.session:


        cursor=connection.cursor()
        cursor.execute("select p.*,c.category,pl.* from  tbl_product as p inner join   tbl_category as c on p.category_id =c.category_id  inner join tbl_plantation as pl on pl.login_id=c.p_login_id ")
        data=cursor.fetchall()
        return render(request,'Master/plantations_product.html',{'data':data})

    else:
       return redirect('/index/')

    # ------------------------ Customer Complaint -----------------

def Complaint_frm(request):
    if 'suname' in request.session:

        return render(request,'Customer/complaint.html')
    else:
       return redirect('/index/')
def save_complaint(request):
    if 'suname' in request.session:
        tbl=complaint()
        tbl.user_login_id=request.session['slogid']
        tbl.complaint_subject=request.POST.get("subject")
        tbl.complaint=request.POST.get("complaint")
        tbl.reply="No"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/Complaint')
    else:
       return redirect('/index/')
def Complaint_list(request):
     if 'suname' in request.session:
        id=request.session['slogid']
        data1 = complaint.objects.filter(user_login_id=id)
        return render(request,'Customer/Complaint_list.html',{'data1':data1})
     else:
       return redirect('/index/')
def delete_complaint(request,id):
    if 'suname' in request.session:
        tbl=complaint.objects.get(complaint_id=id)
        tbl.delete()
        messages.add_message(request, messages.INFO, 'Deleted successfully.')
        return redirect('/Complaint_list')
    else:
       return redirect('/index/')

    # ----------------Admin Complaint -------------
def view_complaints(request):
    if 'suname' in request.session:
        cursor=connection.cursor()
        cursor.execute("select c.*,u.* from  tbl_complaint  as c inner join  tbl_user_register as u  on c.user_login_id =u.login_id where c.reply='No'  order by c.complaint_id desc")
        data=cursor.fetchall()
        return render(request,'Master/view_complaints.html',{'data':data})
    else:
       return redirect('/login')
def replied_list(request):
    if 'suname' in request.session:
        cursor=connection.cursor()
        cursor.execute("select c.*,u.* from  tbl_complaint  as c inner join  tbl_user_register as u  on c.user_login_id =u.login_id where c.reply!='No' order by c.complaint_id desc")
        data=cursor.fetchall()
        return render(request,'Master/replied_complaints.html',{'data':data})
    else:
       return redirect('/login')
def adm_reply_complaint(request,id):
    if 'suname' in request.session:

        return render(request,'Master/reply_complaint.html',{'id':id})
    else:
       return redirect('/login')
def add_reply(request,id):
    tbl=complaint.objects.get(complaint_id=id)
    tbl.reply=request.POST.get("reply")
    tbl.save()
    return redirect('/replied_list')

# ------------------plantation View Gallery -------------------
def view_gallery(request):
    if 'suname' in request.session:

        data=gallery.objects.all()
        return render(request,'Plantation/view_gallery.html',{'data':data})
    else:
       return redirect('/login')
def view_events(request):
    if 'suname' in request.session:

        data=events.objects.all()
        return render(request,'Plantation/events.html',{'data':data})
    else:
       return redirect('/login')

# ----------------Add Tender --------------

def add_tender(request):
    if 'suname' in request.session:

        return render(request,'Plantation/add_tender.html')
    else:
       return redirect('/index/')

def save_tender(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        tbl=tender()
        tbl.subject=request.POST.get("subject")
        tbl.description=request.POST.get("description")
        tbl.amount=request.POST.get("amount")
        tbl.duedate=request.POST.get("date")
        tbl.p_login_id=logid
        image=request.FILES['image']

        split_tup = os.path.splitext(image.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,image)
        url1=obj.url(file)
        tbl.image=url1

        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_tender')
    else:
        return redirect('/index/')
def view_tender(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        data=tender.objects.filter(p_login_id=logid)
        return render(request,'Plantation/view_tender.html',{'data':data})
    else:
       return redirect('/index/')
def view_customer_tender(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select t.*,p.* from  tbl_tender  as t inner join  tbl_plantation as p  on t.p_login_id =p.login_id where t.duedate >= CURDATE() and t.tender_id not in (select tender_id from tbl_tender_quote where user_login_id="+str(logid)+")")
        data=cursor.fetchall()
        cursor.execute("select t.*,p.* from  tbl_tender  as t inner join  tbl_plantation as p  on t.p_login_id =p.login_id where t.duedate >= CURDATE() and t.tender_id in (select tender_id from tbl_tender_quote where user_login_id="+str(logid)+")")
        data2=cursor.fetchall()
        return render(request,'Customer/view_tender.html',{'data':data,'data2':data2})
    else:
       return redirect('/index/')
def tender_request(request,id):
    if 'suname' in request.session:
        return render(request,'Plantation/tender_request.html',{'id':id})
    else:
       return redirect('/index/')

def save_cust_tender(request,id):
    if 'suname' in request.session:
        logid= request.session['slogid']
        tbl=tender_quote()
        tbl.tender_amount=request.POST.get("amount")
        tbl.tender_id=id
        tbl.user_login_id=logid


        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/view_customer_tender/')
    else:
        return redirect('/index/')
def accepted_tenders(request):
    if 'suname' in request.session:
            logid= request.session['slogid']
            cursor=connection.cursor()
            cursor.execute("select t.*,p.*,tq.* from  tbl_tender_quote as tq inner join  tbl_tender as t on tq.tender_id=t.tender_id inner join  tbl_plantation as p  on t.p_login_id =p.login_id  where tq.status=1 and tq.user_login_id="+str(logid))
            data=cursor.fetchall()
            return render(request,'Customer/accepted_tender.html',{'data':data})
    else:
        return redirect('/index/')

def tender_application(request,id):
    if 'suname' in request.session:
            logid= request.session['slogid']
            cursor=connection.cursor()
            cursor.execute("select t.*,tq.*,u.* from  tbl_tender_quote as tq inner join  tbl_tender as t on tq.tender_id=t.tender_id inner join  tbl_plantation as p  on t.p_login_id =p.login_id inner join  tbl_user_register as u  on tq.user_login_id =u.login_id  where  t.p_login_id="+str(logid)+" and tq.tender_id="+str(id)+" and t.duedate >= CURDATE()  and tq.tender_id not in (select tender_id from tbl_tender_quote where status=1) order by tq.tender_amount")
            data=cursor.fetchall()
            return render(request,'Plantation/tender_application.html',{'data':data})
    else:
        return redirect('/index/')
def Accept_quote(request,id):
    if 'suname' in request.session:
        tbl=tender_quote.objects.get(tender_quote_id=id)
        tbl.status=1
        tbl.save()
        messages.add_message(request, messages.INFO, 'Accepted successfully.')
        return redirect('/view_tender/')
    else:
        return redirect('/index/')


def accepted_tender(request,):
    if 'suname' in request.session:
            logid= request.session['slogid']
            cursor=connection.cursor()
            cursor.execute("select t.*,tq.*,u.* from  tbl_tender_quote as tq inner join  tbl_tender as t on tq.tender_id=t.tender_id inner join  tbl_plantation as p  on t.p_login_id =p.login_id inner join  tbl_user_register as u  on tq.user_login_id =u.login_id  where  t.p_login_id="+str(logid)+"  and t.duedate >= CURDATE()  and tq.tender_id  in (select tender_id from tbl_tender_quote where status=1) order by tq.tender_amount")
            data=cursor.fetchall()
            return render(request,'Plantation/accepted_tender.html',{'data':data})
    else:
        return redirect('/index/')

    # ---------------------------Tourist Requests----------------
def tourist_request(request):
    if 'suname' in request.session:
        data1 = state.objects.all()
        return render(request,'Customer/tourist_request.html',{'data':data1})
    else:
       return redirect('/index/')
def save_tourist_request(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        tbl=tourist_requests()
        tbl.Name=request.POST.get("Name")
        tbl.nationality=request.POST.get("nationality")
        tbl.purpose=request.POST.get("purpose")
        tbl.description=request.POST.get("description")
        tbl.p_login_id=request.POST.get("plantation")
        tbl.purpose=request.POST.get("purpose")
        tbl.date_visiting=request.POST.get("date_visit")
        tbl.user_login_id=logid
        tbl.status="Not Approved"
        identity_proof=request.FILES['identity_proof']

        split_tup = os.path.splitext(identity_proof.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,identity_proof)
        url1=obj.url(file)
        tbl.identity_proof=url1
        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/tourist_request/')
    else:
        return redirect('/index/')
def tourist_requests_status(request):
    if 'suname' in request.session:
            logid= request.session['slogid']
            cursor=connection.cursor()
            cursor.execute("select r.*,p.* from  tbl_tourist_request as r inner join   tbl_plantation as p  on r.p_login_id =p.login_id  where r.user_login_id="+str(logid))
            data=cursor.fetchall()
            return render(request,'Customer/tourist_requests_status.html',{'data':data})
    else:
        return redirect('/index/')

def cust_gallery(request):
    if 'suname' in request.session:

        data=gallery.objects.all()
        return render(request,'Customer/view_gallery.html',{'data':data})
    else:
       return redirect('/login')
def cust_events(request):
    if 'suname' in request.session:

        data=events.objects.all()
        return render(request,'Customer/events.html',{'data':data})
    else:
       return redirect('/login')
def tender_details(request):
    if 'suname' in request.session:

        cursor=connection.cursor()
        cursor.execute("select t.*,tq.*,p.*,u.* from  tbl_tender_quote as tq inner join  tbl_tender as t on tq.tender_id=t.tender_id inner join  tbl_plantation as p  on t.p_login_id =p.login_id inner join  tbl_user_register as u  on tq.user_login_id =u.login_id  where t.duedate >= CURDATE()  and tq.tender_id  in (select tender_id from tbl_tender_quote where status=1) order by tq.tender_amount")
        data=cursor.fetchall()
        return render(request,'Master/tender_details.html',{'data':data})
    else:
       return redirect('/login')

def tourist_visit_details(request):
    if 'suname' in request.session:

        cursor=connection.cursor()
        cursor.execute("select r.*,p.*,u.* from  tbl_tourist_request as r inner join   tbl_plantation as p  on r.p_login_id =p.login_id inner join  tbl_user_register as u  on r.user_login_id =u.login_id")
        data=cursor.fetchall()

        return render(request,'Master/tourist_visit_details.html',{'data':data})
    else:
       return redirect('/login')
def view_tourist_request(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select r.*,p.*,u.* from  tbl_tourist_request as r inner join   tbl_plantation as p  on r.p_login_id =p.login_id inner join  tbl_user_register as u  on r.user_login_id =u.login_id where  r.p_login_id="+str(logid)+" and r.status='Not Approved'")
        data=cursor.fetchall()

        return render(request,'Plantation/tourist_visit_details.html',{'data':data})
    else:
       return redirect('/login')
def accepted_request_list(request):
    if 'suname' in request.session:
        logid= request.session['slogid']
        cursor=connection.cursor()
        cursor.execute("select r.*,p.*,u.* from  tbl_tourist_request as r inner join   tbl_plantation as p  on r.p_login_id =p.login_id inner join  tbl_user_register as u  on r.user_login_id =u.login_id where  r.p_login_id="+str(logid)+" and r.status='Approved'")
        data=cursor.fetchall()

        return render(request,'Plantation/accepted_request_list.html',{'data':data})
    else:
       return redirect('/login')
def tourist_accept(request,id):
    if 'suname' in request.session:
        tbl=tourist_requests.objects.get(tourist_request_id=id)
        tbl.status="Approved"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Approved successfully.')
        return redirect('/view_tourist_request/')
    else:
       return redirect('/index/')
def tourist_reject(request,id):
    if 'suname' in request.session:
        tbl=tourist_requests.objects.get(tourist_request_id=id)
        tbl.status="Rejected"
        tbl.save()
        messages.add_message(request, messages.INFO, 'Rejected successfully.')
        return redirect('/view_tourist_request/')
    else:
       return redirect('/index/')
def payment(request,id):
    if 'suname' in request.session:
        data=order.objects.filter(check_no_order=id)
        sum=0
        for i in data:
            sum+=i.amount


        return render(request,'Customer/payment.html',{'sum':sum,'check_no1':id})
    else:
       return redirect('/index/')
def pay_action(request):
    if 'suname' in request.session:
        id=request.POST.get("cno")
        order.objects.filter(check_no_order=id).update(status="Paid")

        cursor=connection.cursor()
        cursor.execute("select o.quantity as oqty,p.quantity as pqty,p.product_id from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id  where o.check_no_order="+str(id))
        data=cursor.fetchall()
        newqty=0
        for i in data:
            newqty=int(i[1])-int(i[0])
            pid=i[2]
            product.objects.filter(product_id=pid).update(quantity=newqty)

        return redirect('/clear_cart/')
    else:
       return redirect('/index/')

def myorder(request):
    if 'suname' in request.session:
        logid= request.session['slogid']

        cursor=connection.cursor()
        cursor.execute("select o.*,p.product,p.quantity,p.image,p.price,u.Name,u.phone_number,u.Email,u.address,pl.* from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id inner join tbl_category as c on p.category_id=c.category_id inner join tbl_user_register as u  on o.user_login_id=u.login_id inner join tbl_plantation as pl on pl.login_id=c.p_login_id where o.user_login_id="+str(logid)+" order by  o.entry_date")
        data=cursor.fetchall()
        return render(request,'Customer/myorder.html',{'data':data})

    else:
       return redirect('/index/')
def clear_cart(request):
    if 'suname' in request.session:

        return render(request,'Customer/clear_cart.html')
    else:
       return redirect('/index/')
def add_qty(request):
    oid=request.GET.get("oid")
    newqty=request.GET.get("newqty")
    order.objects.filter(order_id=oid).update(quantity=newqty)
    data=[]
    try:

        cursor=connection.cursor()
        cursor.execute("select p.price from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id  where o.order_id="+str(oid))
        data2=cursor.fetchall()

        for i in data2:
            nprice=int(i[0])*int(newqty)
            order.objects.filter(order_id=oid).update(amount=nprice)
            data1 = {
            'price':nprice
                    }
    except Exception:
        data['error_message'] = 'error'
        return JsonResponse(data)
    return JsonResponse(data1)
def sub_qty(request):
    oid=request.GET.get("oid")
    newqty=request.GET.get("newqty")
    order.objects.filter(order_id=oid).update(quantity=newqty)
    data=[]
    try:

        cursor=connection.cursor()
        cursor.execute("select p.price from  tbl_order as o inner join   tbl_product as p on p.product_id =o.product_id  where o.order_id="+str(oid))
        data2=cursor.fetchall()

        for i in data2:
            nprice=int(i[0])*int(newqty)
            order.objects.filter(order_id=oid).update(amount=nprice)
            data1 = {
            'price':nprice
                    }
    except Exception:
        data['error_message'] = 'error'
        return JsonResponse(data)
    return JsonResponse(data1)
def remove_order(request):
    if 'suname' in request.session:
        oid=request.GET.get("oid")
        tbl=order.objects.get(order_id=oid)
        tbl.delete()



def save_employee(request):
    if 'suname' in request.session:
        id=request.session['slogid']
        tbl=employee()
        tbl.firstename=request.POST.get("firstname")
        tbl.lastname=request.POST.get("lastname")
        tbl.address=request.POST.get("address")
        tbl.email_id=request.POST.get("email")
        tbl.dob=request.POST.get("dob")
        tbl.gender=request.POST.get("gender")
        tbl.phone_number=request.POST.get("phone_number")
        tbl.joining_date=request.POST.get("joining_date")
        tbl.qualification=request.POST.get("qualification")
        tbl.desingnation=request.POST.get("designation")
        tbl.p_login_id=id
        photo=request.FILES['photo']

        split_tup = os.path.splitext(photo.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,photo)
        url1=obj.url(file)
        tbl.photo=url1
        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_employee/')
    else:
        return redirect('/login')
def add_employee(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    # data=employee.objects.filter(p_login_id=id)
    return render(request,'Plantation/employee.html')
 else:
      return redirect('/index/')

def Employee_list(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    data=employee.objects.filter(p_login_id=id)
    return render(request,'Plantation/Employee_list.html',{'data':data})
 else:
      return redirect('/index/')

def delete_employee(request,id):
 if 'suname' in request.session:
    tbl=employee.objects.get(employee_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/Employee_list/')
 else:
      return redirect('/index/')

def edit_employee(request,id):
 if 'suname' in request.session:


    data=employee.objects.get(employee_id=id)
    return render(request,'Plantation/edit_employee.html',{'data':data})
 else:
      return redirect('/index/')
def update_employee(request,id):
    if 'suname' in request.session:
        tbl=employee.objects.get(employee_id=id)
        if len(request.FILES) != 0:

            photo=request.FILES['photo']
            split_tup = os.path.splitext(photo.name)
            file_extension = split_tup[1]
            # folder path
            dir_path = settings.MEDIA_ROOT
            count = 0
            # Iterate directory
            for path in os.listdir(dir_path):
            # check if current path is a file
                if os.path.isfile(os.path.join(dir_path, path)):
                    count += 1
            filecount=count+1
            filename=str(filecount)+"."+file_extension
            obj=FileSystemStorage()
            file=obj.save(filename,photo)
            url1=obj.url(file)
            tbl.photo=url1
        tbl.firstename=request.POST.get("firstname")
        tbl.lastname=request.POST.get("lastname")
        tbl.address=request.POST.get("address")
        tbl.email_id=request.POST.get("email")
        tbl.dob=request.POST.get("dob")
        tbl.gender=request.POST.get("gender")
        tbl.phone_number=request.POST.get("phone_number")
        tbl.joining_date=request.POST.get("joining_date")
        tbl.qualification=request.POST.get("qualification")
        tbl.desingnation=request.POST.get("designation")

        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/Employee_list')
    else:
      return redirect('/index/')


def add_dealers(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    # data=dealer.objects.filter(p_login_id=id)
    return render(request,'Plantation/dealer.html')
 else:
      return redirect('/index/')
def save_dealer(request):
    if 'suname' in request.session:
        id=request.session['slogid']
        tbl=dealer()
        tbl.company_name=request.POST.get("companyname")
        tbl.firstename=request.POST.get("firstname")
        tbl.lastname=request.POST.get("lastname")
        tbl.address=request.POST.get("address")
        tbl.email_id=request.POST.get("email")
        tbl.gender=request.POST.get("gender")
        tbl.phone_number=request.POST.get("phone_number")
        tbl.p_login_id=id
        photo=request.FILES['photo']

        split_tup = os.path.splitext(photo.name)
        file_extension = split_tup[1]
        # folder path
        dir_path = settings.MEDIA_ROOT
        count = 0
        # Iterate directory
        for path in os.listdir(dir_path):
        # check if current path is a file
            if os.path.isfile(os.path.join(dir_path, path)):
                count += 1
        filecount=count+1
        filename=str(filecount)+"."+file_extension
        obj=FileSystemStorage()
        file=obj.save(filename,photo)
        url1=obj.url(file)
        tbl.photo=url1
        tbl.save()
        messages.add_message(request, messages.INFO, 'Added successfully.')
        return redirect('/add_dealers/')
    else:
        return redirect('/login')
def dealers_list(request):
 if 'suname' in request.session:
    id=request.session['slogid']
    data=dealer.objects.filter(p_login_id=id)
    return render(request,'Plantation/dealers_list.html',{'data':data})
 else:
      return redirect('/index/')

def delete_dealer(request,id):
 if 'suname' in request.session:
    tbl=dealer.objects.get(dealer_id=id)
    tbl.delete()
    messages.add_message(request, messages.INFO, 'Deleted successfully.')
    return redirect('/dealers_list/')
 else:
      return redirect('/index/')
def edit_dealer(request,id):
 if 'suname' in request.session:


    data=dealer.objects.get(dealer_id=id)
    return render(request,'Plantation/edit_dealer.html',{'data':data})
 else:
      return redirect('/index/')

def update_dealer(request,id):
    if 'suname' in request.session:
        tbl=dealer.objects.get(dealer_id=id)
        if len(request.FILES) != 0:

            photo=request.FILES['photo']
            split_tup = os.path.splitext(photo.name)
            file_extension = split_tup[1]
            # folder path
            dir_path = settings.MEDIA_ROOT
            count = 0
            # Iterate directory
            for path in os.listdir(dir_path):
            # check if current path is a file
                if os.path.isfile(os.path.join(dir_path, path)):
                    count += 1
            filecount=count+1
            filename=str(filecount)+"."+file_extension
            obj=FileSystemStorage()
            file=obj.save(filename,photo)
            url1=obj.url(file)
            tbl.photo=url1
        tbl.company_name=request.POST.get("companyname")
        tbl.firstename=request.POST.get("firstname")
        tbl.lastname=request.POST.get("lastname")
        tbl.address=request.POST.get("address")
        tbl.email_id=request.POST.get("email")
        tbl.gender=request.POST.get("gender")
        tbl.phone_number=request.POST.get("phone_number")
        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/Employee_list')
    else:
      return redirect('/index/')

