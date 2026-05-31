from django.urls import path
from .views import *

urlpatterns=[
    path('', home),
    path('portfolio/', portfolio),
    path('contacts/', contacts),
    path('applications/',applications),
    path('list_applications/', Applications.as_view()),
]