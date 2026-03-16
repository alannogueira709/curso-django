from django.contrib import admin
from django.urls import path
from recipes.views import home, contact_view, about_view



urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', about_view ),    
    path('', home),
    path('contact/', contact_view)
]
