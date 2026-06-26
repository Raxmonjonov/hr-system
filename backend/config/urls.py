from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.conf import settings
from rest_framework_simplejwt.views import TokenRefreshView
from pathlib import Path


def frontend(request):
    html_file = Path(settings.BASE_DIR).parent / 'frontend' / 'index.html'
    with open(html_file, 'r', encoding='utf-8') as f:
        return HttpResponse(f.read(), content_type='text/html')


urlpatterns = [
    path('', frontend),
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/employees/', include('employees.urls')),
    path('api/tasks/', include('tasks.urls')),
]
