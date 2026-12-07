"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""





"""
URL configuration for config project.
"""

from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework.authtoken.views import obtain_auth_token


def custom_404(request, exception):
    return JsonResponse({
        'success': False,
        'message': 'Not found',
        'errors': None
    }, status=404)


urlpatterns = [

    path('admin/', admin.site.urls),
    path('', include('bookings.urls')),
    path('api/token/', obtain_auth_token, name='api-token'),

]


handler404 = 'config.urls.custom_404'
