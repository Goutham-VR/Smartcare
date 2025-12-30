from django.urls import path
from Admin import views
app_name="Admin"
urlpatterns = [
    path('District/', views.District,name="District"),
    path('deletedistrict/<int:id>',views.deletedistrict,name="deletedistrict"),
    path('editdistrict/<int:id>',views.editdistrict,name="editdistrict"),
    path('deleteadmin/<int:id>',views.deleteadmin,name="deleteadmin"),
    path('editadmin/<int:id>',views.editadmin,name="editadmin"),
    path('AdminRegistration/',views.AdminRegistration,name="AdminRegistration"),
    path('Category/',views.Category,name="Category"),
    path('deletecategory/<int:id>',views.deletecategory,name="deletecategory"),
    path('editcategory/<int:id>',views.editcategory,name="editcategory"),
    path('deletebrand/<int:id>',views.deletebrand,name="deletebrand"),
    path('editbrand/<int:id>',views.editbrand,name="editbrand"),
    path('Place/',views.Place,name="Place"),
    path('deleteplace/<int:id>',views.deleteplace,name="deleteplace"),
    path('editplace/<int:id>',views.editplace,name="editplace"),

    path('AddDoctor/',views.AddDoctor,name="AddDoctor"),
    path('viewdoctor/',views.viewdoctor,name="viewdoctor"),
    path('deletedoctor/<int:id>',views.deletedoctor,name="deletedoctor"),

    path('AddLab/',views.AddLab,name="AddLab"),
    path('viewlab/',views.viewlab,name="viewlab"),
    path('deletelab/<int:id>',views.deletelab,name="deletelab"),

    path('ViewComplaint/',views.ViewComplaint,name="ViewComplaint"),
    path('Reply/<int:id>',views.Reply,name="Reply"),
    path('RepliedComplaint/',views.RepliedComplaint,name="RepliedComplaint"),
    path('homepage/',views.homepage,name="homepage"),
    path('viewbooking/',views.viewbooking,name="viewbooking"),
    path('logout/',views.logout,name="logout"),
    path('paid/<int:id>',views.paid,name="paid"),
]