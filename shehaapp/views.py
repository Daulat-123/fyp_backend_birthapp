from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import AllowAny
from .models import (
    User, Region, District, Ward, Sheha,
    Child, Mother, Father, BirthReport
)
from .serializers import (
    UserSerializer, RegionSerializer, DistrictSerializer, WardSerializer, ShehaSerializer,
    ChildSerializer, MotherSerializer, FatherSerializer, BirthReportSerializer
)


# -------------------------
# Permissions - customize as needed
# -------------------------
class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Only admins can modify, others read-only.
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


# -------------------------
# ViewSets
# -------------------------
class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class DistrictViewSet(viewsets.ModelViewSet):
    queryset = District.objects.all()
    serializer_class = DistrictSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['region__name']
    search_fields = ['name']


class WardViewSet(viewsets.ModelViewSet):
    queryset = Ward.objects.all()
    serializer_class = WardSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['district__name']
    search_fields = ['name']


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['username', 'email']

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return super().get_permissions()


class ShehaViewSet(viewsets.ModelViewSet):
    queryset = Sheha.objects.all()
    serializer_class = ShehaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['ward__name', 'user__username']
    search_fields = ['user__username']


class MotherViewSet(viewsets.ModelViewSet):
    queryset = Mother.objects.all()
    serializer_class = MotherSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['place_of_birth_district__name', 'place_of_residence_district__name', 'marital_status']
    search_fields = ['first_name', 'last_name']


class FatherViewSet(viewsets.ModelViewSet):
    queryset = Father.objects.all()
    serializer_class = FatherSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['place_of_birth_district__name', 'place_of_residence_district__name']
    search_fields = ['first_name', 'last_name']


class ChildViewSet(viewsets.ModelViewSet):
    queryset = Child.objects.all()
    serializer_class = ChildSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['gender', 'birth_status', 'birth_type', 'place_of_birth_district__name']
    search_fields = ['first_name', 'last_name']


class BirthReportViewSet(viewsets.ModelViewSet):
    queryset = BirthReport.objects.all()
    serializer_class = BirthReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['reporter__username', 'reporter_relation', 'date']
    search_fields = ['child__first_name', 'mother__first_name', 'father__first_name']



from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import UserSerializer  # you should create this serializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_me(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)




class WardsInDistrictViewSet(viewsets.ModelViewSet):
    queryset = Ward.objects.all()
    serializer_class = WardSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        district = self.request.query_params.get('district')
        if district:
            return Ward.objects.filter(district=district)
        return Ward.objects.all()


class BirthReportForUserViewSet(viewsets.ModelViewSet):
    queryset = BirthReport.objects.all()
    serializer_class = BirthReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.query_params.get('user')
        if user:
            return BirthReport.objects.filter(reporter=user)
        return BirthReport.objects.all()


class BirthReportForShehaViewSet(viewsets.ModelViewSet):
    serializer_class = BirthReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user  # Get the authenticated user
        try:
            sheha = Sheha.objects.get(user=user)  # Get the Sheha for the authenticated user
            ward = sheha.ward  # Get the ward of the Sheha
            return BirthReport.objects.filter(child__place_of_birth_ward=ward)  # Filter birth reports by the ward
        except Sheha.DoesNotExist:
            return BirthReport.objects.none()  # If the user is not a Sheha, return an empty queryset
        # return BirthReport.objects.all()
    
