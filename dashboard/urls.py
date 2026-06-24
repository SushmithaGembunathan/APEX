from django.urls import path
from .views import home,add_dsa
urlpatterns = [
    path('', home, name='home'),
    path('add-dsa/', add_dsa, name='add_dsa'),
]