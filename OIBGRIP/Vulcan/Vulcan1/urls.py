from django.urls import path,include
from .views import *
from .views import showallstudents

urlpatterns = [
    path('studentview1/', studentview1, name='studentview1'),
    path('showallstudents/', showallstudents, name='showallstudents'),
    path('datastudent/', studentview1, name='datastudent'),
    path('allStudents/', showallstudents, name='allStudents'),
    path('editdata/', editdata, name='editdata'),
    path('demostudentform/', demostudentform, name='demostudentform'),
    path('StudentModelView/', StudentModelView, name='StudentModelView'),
]