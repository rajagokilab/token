from django.urls import path
from .views import MyTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('login/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
from .views import NormalUserView, AdminOnlyView

urlpatterns += [
    path('normal/', NormalUserView.as_view(), name='normal-view'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin-view'),
]
from .views import NormalUserView, AdminOnlyView

urlpatterns += [
    path('normal/', NormalUserView.as_view(), name='normal-view'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin-view'),
]
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
