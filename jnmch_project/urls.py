"""jnmch_project URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from accounts.views import home_page

urlpatterns = [
    path("", home_page, name="home"),
    path("admin/", admin.site.urls),

    # Frontend (server-rendered) routes
    path("accounts/", include("accounts.urls")),
    path("reports/", include("reports.urls")),

    # REST APIs
    path("api/accounts/", include("accounts.api_urls")),
    path("api/otp/", include("otp.urls")),
    path("api/reports/", include("reports.api_urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
