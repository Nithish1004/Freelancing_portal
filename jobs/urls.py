from django.urls import path, include
from .views import index, FreelancerListView, FreelancerDetailView

urlpatterns = [
    path('', FreelancerListView.as_view(), name='freelancer-list'),
    path('developer/<int:pk>/', FreelancerDetailView.as_view(), name='freelancer-detail'),
]
