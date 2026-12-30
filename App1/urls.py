from django.urls import include, path
from rest_framework.routers import DefaultRouter        
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework_simplejwt.views import TokenBlacklistView
from rest_framework.authtoken.views import obtain_auth_token
from . import views
router = DefaultRouter()
router.register('students-viewset', views.StudentViewSet)

urlpatterns = [
    path('', views.home, name='home'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('student-form/', views.student_form, name='student_form'),
    path('register/', views.register, name='register'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('api/students/', views.student_api, name='student_api'),
    path('api/students/<int:id>/', views.single_student_api, name='single_student_api'),
    path('api/students/update/<int:id>/', views.update_student_api, name='update_student_api'),
    path('api/students/delete/<int:id>/', views.delete_student_api, name='delete_student_api'),
    path('api/students/partial-update/<int:id>/', views.partial_update_student_api, name='partial_update_student_api'),
    path('api/token/', TokenObtainPairView.as_view(), name='api_token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='api_token_refresh'),
    path('api/token/jwt/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/', include(router.urls)),
  path('api/token/blacklist/', TokenBlacklistView.as_view(), name='token_blacklist'),  
]   
