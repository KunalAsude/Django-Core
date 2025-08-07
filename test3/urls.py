
from django.contrib import admin
from django.urls import path,include
from test3.views import test3_file,second


urlpatterns = [
    path('pre/',test3_file),
    path('second/',second)

]
