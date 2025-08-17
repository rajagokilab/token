# myproject/urls.py
from django.contrib import admin
from django.urls import path, include
from .views import home  # import the home view correctly

urlpatterns = [
    path('admin/', admin.site.urls),       # admin panel
    path('api/', include('api.urls')),     # include API urls
    path('', home, name='home'),           # homepage
]
