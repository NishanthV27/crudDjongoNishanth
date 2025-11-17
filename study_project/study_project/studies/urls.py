from django.urls import path
from .views import *

urlpatterns = [
    path('', StudyListView.as_view(), name='study_list'),
    path('add/', StudyCreateView.as_view(), name='study_add'),
    path('edit/<int:pk>/', StudyUpdateView.as_view(), name='study_edit'),
    path('delete/<int:pk>/', StudyDeleteView.as_view(), name='study_delete'),
    path('view/<int:pk>/', StudyDetailView.as_view(), name='study_view'),
    

]
