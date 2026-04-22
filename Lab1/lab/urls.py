from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('courses/', include('course.urls')),
    path('trainees/', include('trainee.urls')),
    path('api/', include('api.urls')),
    path('api-auth/', include('rest_framework.urls')), # Adds login/logout to Browsable API
    path('', RedirectView.as_view(url='courses/', permanent=False)), # Redirect root URL to courses
]
