from django.contrib import admin
from django.urls import path,include
from library.views import Home
urlpatterns = [
    path('admin/', admin.site.urls),
    path('library/',include("library.urls")),
    path('',Home.as_view(),name="show_home")
]
