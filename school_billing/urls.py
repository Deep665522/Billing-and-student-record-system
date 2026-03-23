from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('billing.urls')),  # 👈 IMPORTANT
    path('admin/', admin.site.urls),
]
