from django.urls import path
from . import views

urlpatterns=[
path("status/",views.healthCheck,name="healthCheck"),
]