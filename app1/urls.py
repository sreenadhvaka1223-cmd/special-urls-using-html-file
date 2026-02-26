from django.urls import path
from app1.views import*
app_name = 'Anything'
urlpatterns = [
    path('sreenadh/',sreenadh,name='sreenadh'),
    path('vaka/',vaka,name='vaka'),
]
