from django.urls import path
from newapp.views import *

urlpatterns = [
    path('', sample, name='sample'),
    path('student/', studentinformation, name='studentinformation'),
    path('teacher/', teacherinformation, name='teacherinformation'),
]
