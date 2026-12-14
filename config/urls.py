from django.contrib import admin
from django.urls import path,include
from library.views import show_home
urlpatterns = [
    path('admin/', admin.site.urls),
    path('library/',include("library.urls")),
    path('',show_home,name="show_home")
]
