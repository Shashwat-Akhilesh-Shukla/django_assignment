from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    RegisterView,
    PatientViewSet,
    DoctorViewSet,
    MappingViewSet,
    PatientDoctorsView,
)

router = DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'mappings', MappingViewSet, basename='mapping')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('', include(router.urls)),
    path('mappings/patient/<int:patient_id>/', PatientDoctorsView.as_view(), name='patient-doctors'),
]
