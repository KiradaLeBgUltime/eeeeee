from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'students', views.StudentViewSet)
router.register(r'books', views.BookViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/overview/', views.dashboard_overview, name='dashboard_overview'),
    path('api/admin/login/', views.AdminAuthToken.as_view(), name='admin_login'),
    path('api/admin/logout/', views.admin_logout, name='admin_logout'),
    path('api/admin/verify/', views.verify_admin, name='verify_admin'),
    path('api/dashboard/', views.DashboardView.as_view(), name='dashboard-api'),
    path('api/auth/login/', views.login, name='login'),
    path('api/auth/logout/', views.logout, name='logout'),
    path('api/auth/profile/', views.profile, name='profile'),
    path('api/book/<int:book_id>/', views.get_book, name='book_api'),
    path("api/book/<int:book_id>/answers/", views.get_book_answers, name="book_answers_api"),
    path("api/audio", views.get_audios)
]
