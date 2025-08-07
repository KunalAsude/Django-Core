
from django.urls import path
from test2.views import greeting


urlpatterns = [
    path('greeting/',greeting)
    
]