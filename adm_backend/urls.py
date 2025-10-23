"""
URL configuration for adm_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/', admin.site.urls),

    # OpenAPI schema and docs
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # Apps
    path('api/auth/', include('accounts.urls')),
    path('api/cadastros/', include('cadastros.urls')),
    path('api/estoque/', include('estoque.urls')),
    path('api/compras/', include('compras.urls')),
    path('api/vendas/', include('vendas.urls')),
    path('api/configuracoes/', include('configuracoes.urls')),
    path('api/fiscal/', include('fiscal.urls')),
    path('api/financeiro/', include('financeiro.urls')),
    path('api/rh/', include('recursos_humanos.urls')),
    path('api/contabilidade/', include('contabilidade.urls')),
    path('api/backoffice/', include('backoffice.urls')),
    path('api/crm/', include('crm.urls')),
    path('api/impostos/', include('impostos.urls')),
    path('api/servicos/', include('servicos.urls')),
]
