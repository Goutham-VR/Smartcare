from django.urls import path
from Doctor import views
app_name="Doctor"
urlpatterns = [
   path('homepage/',views.homepage,name="homepage"),
    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('changepassword/',views.changepassword,name="changepassword"),
    path('viewbooking/',views.viewbooking,name="viewbooking"),
    path('addprescription/<int:pid>',views.addprescription,name="addprescription"),
    path('test/<int:tid>',views.test,name="test"),
    path('accept/<int:id>',views.accept,name="accept"),
    path('reject/<int:id>',views.reject,name="reject"),
    path('viewreport/<int:id>',views.viewreport,name="viewreport"),
    path('logout/',views.logout,name="logout"),

    
]