# # urls.py
# from django.urls import path, include
# from .views import (
#     custom_login_view,
#     DistrictViewSet, WardViewSet, ShehaViewSet,
#     MotherViewSet, FatherViewSet, ChildViewSet,
#     BirthReporterViewSet, BirthReportViewSet, logout_view
# )
# from rest_framework.routers import DefaultRouter
# from rest_framework_simplejwt.views import (
#     TokenRefreshView,
# )

# router = DefaultRouter()
# router.register('districts', DistrictViewSet)
# router.register('wards', WardViewSet)
# router.register('shehas', ShehaViewSet)
# router.register('mothers', MotherViewSet)
# router.register('fathers', FatherViewSet)
# router.register('children', ChildViewSet)
# router.register('reporters', BirthReporterViewSet)
# router.register('birth-reports', BirthReportViewSet)


# urlpatterns = [
#     path('', include(router.urls)),
#     path('login/', custom_login_view, name='jwt-login'),
#     path('logout/', logout_view, name='logout'),
#     path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
# ]





from rest_framework import routers
from django.urls import path, include
from .views import (
    UserViewSet, RegionViewSet, DistrictViewSet, WardViewSet, ShehaViewSet,
    MotherViewSet, FatherViewSet, ChildViewSet, BirthReportViewSet, user_me, WardsInDistrictViewSet, BirthReportForUserViewSet, BirthReportForShehaViewSet
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = routers.DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'regions', RegionViewSet)
router.register(r'districts', DistrictViewSet)
router.register(r'wards', WardViewSet)
router.register(r'shehas', ShehaViewSet)
router.register(r'mothers', MotherViewSet)
router.register(r'fathers', FatherViewSet)
router.register(r'children', ChildViewSet)
router.register(r'birth-reports', BirthReportViewSet)
router.register(r'wards-district', WardsInDistrictViewSet, basename='wards-district')
router.register(r'birth-reports-by-user', BirthReportForUserViewSet, basename='birth-reports-by-user'),
router.register(r'birth-reports-by-sheha', BirthReportForShehaViewSet, basename='birth-reports-by-sheha')

urlpatterns = [
    path('', include(router.urls)),
    path('user/me/', user_me, name='user-me'),

    # JWT login api
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
