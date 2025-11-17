from django.contrib import admin
from django.urls import path, include   # ← include added

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('studies.urls')),   # ← this connects your app URLs
]
