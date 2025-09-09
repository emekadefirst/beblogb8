from django.urls import path
from .views import index, detail


urlpatterns = [
    path('', index, name="homepage"),
    path('detail/<int:id>', detail, name='detail')
]