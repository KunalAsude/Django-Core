
from django.urls import path
from test1.views import learn_django


urlpatterns = [
    path('learn_django/',learn_django,{'Status':'OK'})
    
]