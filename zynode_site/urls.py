"""
URL configuration for zynode_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin # type: ignore
from django.urls import path, include # type: ignore
from core.views import home, acceuil, dev_web, dev_mobile, simuler_devis_test
urlpatterns = [
    path('', home),
    path('acceuil/', acceuil, name='acceuil'),
    path('dev_web/', dev_web, name='dev_web'),
    path('dev_mobile/', dev_mobile, name='dev_mobile'),
    path('simuler_devis_test/', simuler_devis_test, name='simuler_devis_test')

]
