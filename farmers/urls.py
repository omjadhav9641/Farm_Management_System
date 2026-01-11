from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('farmerdetails/', views.farmerdetails, name='farmerdetails'),
    path('agroproducts/', views.agroproducts, name='agroproducts'),
    path('addagroproduct/', views.addagroproduct, name='addagroproduct'),
    path('triggers/', views.triggers, name='triggers'),
    path('addfarming/', views.addfarming, name='addfarming'),
    path('delete/<int:rid>/', views.delete, name='delete'),
    path('edit/<int:rid>/', views.edit, name='edit'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('test/', views.test, name='test'),
]