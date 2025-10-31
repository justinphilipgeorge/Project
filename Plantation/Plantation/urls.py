"""Plantation URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
1. Add an import:  from my_app import views
2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
1. Add an import:  from other_app.views import Home
2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
1. Import the include() function: from django.urls import include, path
2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from PlantationApp import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
path('admin/', admin.site.urls),
path('',views.index),
path('index/',views.index),
path('login_action/', views.sign_in_process),
path('customer_action/', views.customer_action),
path('Customer/', views.Customer),
path('Plantation/', views.Plantation),
path('admin_home/', views.admin_home),
path('admin_logout/', views.admin_logout),

path('check_username/', views.check_username, name='check_username'),
path('display_district/', views.display_district, name='display_district'),
path('display_plantation/', views.display_plantation, name='display_plantation'),


#registration
path('plantation_registration/', views.plantation_registration),
path('save_plantation/', views.save_plantation),


#admin


path('approve_plantation/', views.approve_plantation),
path('approve/<int:id>', views.approve),
path('reject/<int:id>', views.reject),
path('plantation_list/', views.plantation_list),

path('add_category/', views.add_category),
path('save_category/', views.save_category),
path('edit_category/<int:id>', views.edit_category),
path('update_category/<int:id>', views.update_category),
path('delete_category/<int:id>', views.delete_category),
#Product
path('add_product/', views.add_product),
path('save_product/', views.save_product),
path('edit_product/<int:id>', views.edit_product),
path('update_product/<int:id>', views.update_product),
path('delete_product/<int:id>', views.delete_product),
path('product_list/', views.product_list),
path('checkout/', views.checkout),

#Product
path('add_gallery/', views.add_gallery),
path('save_gallery/', views.save_gallery),
path('edit_gallery/<int:id>', views.edit_gallery),
path('update_gallery/<int:id>', views.update_gallery),
path('delete_gallery/<int:id>', views.delete_gallery),
path('gallery_list/', views.gallery_list),

#Product
path('add_events/', views.add_events),
path('save_events/', views.save_events),
path('edit_events/<int:id>', views.edit_events),
path('update_events/<int:id>', views.update_events),
path('delete_events/<int:id>', views.delete_event),
path('manage_events/', views.events_list),

#Complaints
path('view_complaints/', views.view_complaints),
path('replied_list/', views.replied_list),
path('adm_reply_complaint/<int:id>', views.adm_reply_complaint),
path('add_reply/<int:id>', views.add_reply),

#  Customer
path('Complaint/', views.Complaint_frm),
path('save_complaint/', views.save_complaint),
path('Complaint_list/', views.Complaint_list),
path('delete_complaint/<int:id>', views.delete_complaint),



path('order_details/', views.order_details),
path('plantations_product/', views.plantations_product),
#order
path('order_list/', views.order_list),
path('deliver/<int:id>', views.deliver),
path('deliverd_list/', views.deliverd_list),
# Plantation - Gallery
path('view_gallery/', views.view_gallery),
path('events/', views.view_events),

#Tender
path('add_tender/', views.add_tender),
path('save_tender/', views.save_tender),
path('view_tender/', views.view_tender),
path('tender_application/<int:id>', views.tender_application),
path('Accept_quote/<int:id>', views.Accept_quote),
path('accepted_tender/', views.accepted_tender),

#Tender Customer
path('view_customer_tender/', views.view_customer_tender),
path('tender_request/<int:id>', views.tender_request),
path('save_cust_tender/<int:id>', views.save_cust_tender),
path('accepted_tenders/', views.accepted_tenders),

# Tourist Request
path('tourist_request/', views.tourist_request),
path('save_tourist_request/', views.save_tourist_request),
path('tourist_requests_status/', views.tourist_requests_status),
path('cust_gallery/', views.cust_gallery),
path('cust_events/', views.cust_events),

# tender Details Admin
path('tender_details/', views.tender_details),
path('tourist_visit_details/', views.tourist_visit_details),

#view_tourist_request
path('view_tourist_request/', views.view_tourist_request),
path('accepted_request_list/', views.accepted_request_list),
path('tourist_accept/<int:id>', views.tourist_accept),
path('tourist_reject/<int:id>', views.tourist_reject),
path('payment/<int:id>', views.payment),
path('pay_action/', views.pay_action),
path('myorder/', views.myorder),
path('clear_cart/', views.clear_cart),


path('add_qty/', views.add_qty, name='add_qty'),
path('sub_qty/', views.add_qty, name='sub_qty'),
path('remove_order/', views.add_qty, name='remove_order'),

# Dealers And Employee
path('add_employee/', views.add_employee),
path('save_employee/', views.save_employee),
path('Employee_list/', views.Employee_list),
path('delete_employee/<int:id>', views.delete_employee),
path('edit_employee/<int:id>', views.edit_employee),
path('update_employee/<int:id>', views.update_employee),




path('add_dealers/', views.add_dealers),
path('save_dealer/', views.save_dealer),
path('dealers_list/', views.dealers_list),
path('delete_dealer/<int:id>', views.delete_dealer),
path('edit_dealer/<int:id>', views.edit_dealer),
path('update_dealer/<int:id>', views.update_dealer),




# Logout

path('user_logout/', views.user_logout),
]
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)