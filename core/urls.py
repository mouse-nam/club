from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("home", views.home, name="home"),
    path("about", views.about, name="about"),
    path("comittee", views.comittee, name="comittee"),
    # path("breeds", views.breeds, name="breeds"),
   
    # path("browser_e_ja_likhbo", views.view_er_ekta_function, name="jetaseta"),

    
]