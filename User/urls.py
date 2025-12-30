from django.urls import path
from User import views
app_name="User"
urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),
    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('viewdoctor/',views.viewdoctor,name="viewdoctor"),
    path('search/', views.search_doctor, name='search_doctor'),
    path('changepassword/',views.changepassword,name="changepassword"),
    path('bookdoctor/<int:bid>',views.bookdoctor,name="bookdoctor"),
    path('mybooking/',views.mybooking,name="mybooking"),
    path('viewprescription/<int:id>',views.viewprescription,name="viewprescription"),
    path('complaint/',views.complaint,name="complaint"),
    path('viewreport/<int:id>',views.viewreport,name="viewreport"),
    path('delbook/<int:id>',views.delbook,name='delbook'),
    path('logout/',views.logout,name="logout"),

    # path('pneumoniaai/',views.pneumoniaai,name="pneumoniaai"),
]
    