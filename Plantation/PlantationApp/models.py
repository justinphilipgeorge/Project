import datetime
from django.db import models

# Create your models here.
# Create your models here.
class login(models.Model):
    login_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=50)
    password=models.TextField(null=True)
    Usertype=models.CharField(max_length=50)
    status=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_login'
class user_register(models.Model):
    user_id=models.AutoField(primary_key=True)
    login_id=models.IntegerField()
    Name=models.CharField(max_length=50, null=True)
    phone_number=models.BigIntegerField(null=True)
    Email=models.CharField(max_length=50)
    Address=models.TextField()
    class Meta:
        db_table='tbl_user_register'
class state(models.Model):
    state_id=models.AutoField(primary_key=True)
    country_id=models.IntegerField()
    state=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_state'

class district(models.Model):
    district_id=models.AutoField(primary_key=True)
    state_id=models.IntegerField()
    district=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_district'
class plantation(models.Model):
    plantation_id=models.AutoField(primary_key=True)
    login_id=models.IntegerField()
    Name=models.CharField(max_length=50, null=True)
    address=models.CharField(max_length=50, null=True)
    ownername=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    phone_number=models.BigIntegerField(null=True)
    area=models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    district_id=models.IntegerField()
    place=models.CharField(max_length=50)

    class Meta:
        db_table='tbl_plantation'
class category(models.Model):
    category_id=models.AutoField(primary_key=True)
    category=models.CharField(max_length=50)
    p_login_id=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_category'
class product(models.Model):
    product_id=models.AutoField(primary_key=True)
    category_id=models.IntegerField()
    product=models.CharField(max_length=50)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    image=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_product'
class order(models.Model):
    order_id=models.AutoField(primary_key=True)
    product_id=models.IntegerField()
    amount=models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    quantity=models.IntegerField()
    status=models.CharField(max_length=50)
    entry_date=models.DateTimeField(default=datetime.datetime.now)
    user_login_id=models.IntegerField()
    check_no_order=models.IntegerField()
    class Meta:
        db_table='tbl_order'
class gallery(models.Model):
    gallery_id=models.AutoField(primary_key=True)
    subject=models.CharField(max_length=50)
    image=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_gallery'
class events(models.Model):
    events_id=models.AutoField(primary_key=True)
    subject=models.CharField(max_length=50)
    description=models.TextField()
    image=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_events'
class complaint(models.Model):
    complaint_id=models.AutoField(primary_key=True)
    complaint_subject=models.CharField(max_length=50)
    complaint=models.CharField(max_length=150)
    user_login_id=models.IntegerField()
    reply=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_complaint'
class tender(models.Model):
    tender_id=models.AutoField(primary_key=True)
    subject=models.CharField(max_length=50)
    description=models.TextField()
    amount=models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    entry_date=models.DateTimeField(default=datetime.datetime.now)
    duedate=models.DateField()
    image=models.CharField(max_length=50)
    p_login_id=models.IntegerField()
    class Meta:
        db_table='tbl_tender'
class tender_quote(models.Model):
    tender_quote_id=models.AutoField(primary_key=True)
    tender_amount=models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)
    tender_id=models.IntegerField()
    user_login_id=models.IntegerField()
    status=models.IntegerField(default=0)
    class Meta:
        db_table='tbl_tender_quote'
class tourist_requests(models.Model):
    tourist_request_id=models.AutoField(primary_key=True)
    Name=models.CharField(max_length=50)
    identity_proof=models.CharField(max_length=50)
    nationality=models.CharField(max_length=50)
    purpose=models.CharField(max_length=50)
    description=models.TextField()
    p_login_id=models.IntegerField()
    user_login_id=models.IntegerField()
    status=models.CharField(max_length=50)
    date_visiting=models.DateField(default=datetime.date.today)
    class Meta:
        db_table='tbl_tourist_request'
class employee(models.Model):
    employee_id=models.AutoField(primary_key=True)
    firstename=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    address=models.TextField()
    email_id=models.CharField(max_length=50)
    joining_date=models.DateField()
    dob=models.DateField()
    gender=models.CharField(max_length=50)
    qualification=models.CharField(max_length=50)
    phone_number=models.BigIntegerField(null=True)
    photo=models.CharField(max_length=50)
    desingnation=models.CharField(max_length=50)
    p_login_id=models.IntegerField()

    class Meta:
        db_table='tbl_employee'
class dealer(models.Model):
    dealer_id=models.AutoField(primary_key=True)
    company_name=models.CharField(max_length=50)
    firstename=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    address=models.TextField()
    email_id=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    phone_number=models.BigIntegerField(null=True)
    photo=models.CharField(max_length=50)
    p_login_id=models.IntegerField()

    class Meta:
        db_table='tbl_dealer'