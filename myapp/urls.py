

from django.urls import path
from .import views

urlpatterns = [
    path('user_register_get/',views.user_register_get),
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),
    path("admin_dashboard_get/",views.admin_dashboard_get),
    path('user_register_post/',views.user_register_post),
    path("admin_view_pharmacy_get/",views.admin_view_pharmacy_get),
    path("admin_view_user_get/",views.admin_view_user_get),
    path("user_dashboard_get/",views.user_dashboard_get),
    # path("pharmacy_dashboard_get/",views.pharmacy_dashboard_get),
    path("pharmacy_register_get/",views.pharmacy_register_get),
    path("pharmacy_register_post/",views.pharmacy_register_post),
    path("pharmacy_dash_get/",views.pharmacy_dash_get),
]
