"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from catalog.views import liste_livres, ajouter_livre # زدت ليك ajouter_livre هنا
from catalog.views import liste_livres, supprimer_livre
from catalog.views import liste_livres, modifier_livre
from django.conf import settings
from django.conf.urls.static import static
# فـ core/urls.py
from catalog.views import dashboard, welcome, liste_livres, ajouter_livre, modifier_livre, supprimer_livre

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. الصفحة الأساسية دابا هي الترحيب
    path('', welcome, name='welcome'), 
    
    # 2. صفحة الكتوبة رديناها فـ /catalogue/ أو أي سمية بغيتي
    path('catalogue/', liste_livres, name='home'), 
    
    path('ajouter/', ajouter_livre, name='ajouter_livre'),
    path('modifier/<int:id>/', modifier_livre, name='modifier_livre'),
    path('supprimer/<int:id>/', supprimer_livre, name='supprimer_livre'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('dashboard/', dashboard, name='dashboard'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)