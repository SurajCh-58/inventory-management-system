from django.urls import path
from account.views import UserDashboardUpdateView
urlpatterns = [
    path('/dashboard',UserDashboardUpdateView.as_view(),name='dashboard')
]
