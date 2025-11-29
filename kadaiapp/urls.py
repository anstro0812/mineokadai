from django.urls import path
from . import views

app_name = 'kadaiapp'

urlpatterns = [
    path('',views.IndexView.as_view(),name='index'),
    path('contact/',views.ContactView.as_view(),name = 'contact'),
    path('tango/',views.TangoView.as_view(),name='tango'),
    path('touroku/',views.TourokuView.as_view(),name='touroku'),
    path('set_done/',views.TourokuSuccessView.as_view(),name = 'set_done'),
    path('delete/<int:pk>/', views.WordDeleteView.as_view(), name='delete'),
]