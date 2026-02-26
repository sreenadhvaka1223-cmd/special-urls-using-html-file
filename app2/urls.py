from django.urls import path
from app2.views import*
app_name = 'Anything'
urlpatterns = [
    path('kanna/',kanna,name='kanna'),
    path('vamsi/',vamsi,name='vamsi'),
]