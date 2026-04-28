
from django.contrib import admin
from django.urls import path

from app.views import TestAPI

urlpatterns = [

    path('test/',TestAPI.as_view(),name='test')
]