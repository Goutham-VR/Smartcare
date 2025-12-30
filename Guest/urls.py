from django.urls import path
from Guest import views
app_name="Guest"
urlpatterns = [
    path("NewUser/",views.NewUser,name="NewUser"),
    path("ajaxplace/",views.ajaxplace,name="ajaxplace"),
    path("Login/",views.Login,name="Login"),
    path("",views.Index,name="Index"),
   
]