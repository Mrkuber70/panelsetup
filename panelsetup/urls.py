from django.urls import path
from twitter import views

urlpatterns = [
    path("login/", views.login_page, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home_page, name="home_page"),
    path("city/", views.city, name="cityside"),
    path("chennai/", views.chennai, name="chennai"),
    path("coimbatore/", views.coimbatore, name="coimbatore"),
    path("ooty/", views.ooty, name="ooty"),
    path("kodaikanal/", views.kodaikanal, name="kodaikanal"),
    path("thiruvallur/", views.thiruvallur, name="thiruvallur"),
    path("salem/", views.salem, name="salem"),
    path("kanyakumari/", views.kanyakumari, name="kanyakumari"),
    path("thiruvarur/", views.thiruvarur, name="thiruvarur"),
    path("dindugal/", views.dindugal, name="dindugal"),
    path("madurai/", views.madurai, name="madurai"),
    path("tanjore/", views.tanjore, name="tanjore"),
    path("theni/", views.theni, name="theni"),
    path("tuticorin/", views.tuticorin, name="tuticorin"),
    path("tirunelvel/", views.tirunelveli, name="tirunelveli"),
    path("cuddalore/", views.cuddalore, name="cuddalore"),
    path("thiruvannamalai/", views.thiruvannamalai, name="thiruvannamalai"),
    path("virudhunagar/", views.virudhunagar, name="virudhunagar"),
    path("vilupuram/", views.vilupuram, name="vilupuram")
]
