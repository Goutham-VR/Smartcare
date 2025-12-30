from django.urls import path
from Basic import views
urlpatterns = [
    path('Sum/', views.Sum,name="name"),
     path('large/', views.large,name="name"),
      path('salary/', views.salary,name="name"),
       path('marklist/', views.marklist,name="name")
]
