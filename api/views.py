from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .models import Patient, Doctor, Mapping
from .serializers import (
    RegisterSerializer,
    PatientSerializer,
    DoctorSerializer,
    MappingSerializer,
)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer


class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Doctor.objects.all().order_by('-created_at')


class MappingViewSet(viewsets.ModelViewSet):
    serializer_class = MappingSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Mapping.objects.all().order_by('-assigned_at')


class PatientDoctorsView(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = DoctorSerializer

    def get(self, request, patient_id):
        patient = get_object_or_404(Patient, id=patient_id)
        mappings = Mapping.objects.filter(patient=patient)
        doctors = [m.doctor for m in mappings]
        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)
