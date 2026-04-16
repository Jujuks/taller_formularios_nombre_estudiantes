from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('asistencia/', include('taller_formularios_nombre_estudiantes.asistencia.urls')),
    path('solicitudes/', include('taller_formularios_nombre_estudiantes.solicitudes.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
