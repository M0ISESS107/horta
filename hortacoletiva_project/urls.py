from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from django.conf import settings
from django.conf.urls.static import static

from horta.api import (
    UsuarioViewSet,
    CanteiroViewSet,
    MutiraoViewSet,
    PresencaViewSet,
    ProducaoViewSet,
    RelatorioViewSet
)

router = routers.DefaultRouter()
router.register(r'usuarios', UsuarioViewSet)
router.register(r'canteiros', CanteiroViewSet)
router.register(r'mutiroes', MutiraoViewSet)
router.register(r'presencas', PresencaViewSet)
router.register(r'producoes', ProducaoViewSet)
router.register(r'relatorios', RelatorioViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),

    # 🔥 Aqui adicionamos as páginas HTML
    path('', include('horta.urls')),

    # API REST
    path('api/', include(router.urls)),
]

# 🔥 Necessário para carregar imagens e CSS no modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
