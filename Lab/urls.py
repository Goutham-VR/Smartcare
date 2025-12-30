from django.urls import path
from Lab import views
app_name="Lab"
urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),
    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('changepassword/',views.changepassword,name="changepassword"),
    path('viewtests/',views.viewtests,name="viewtests"),
    path('pneumoniaai/<int:id>',views.pneumoniaai,name="pneumoniaai"),
    path('logout/',views.logout,name="logout"),
]