"""
URL configuration for work_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from tkinter.font import names
# from lib2to3.fixes.fix_input import context
# from tkinter.font import names
# from xml.etree.ElementInclude import include

from django.contrib import admin
from django.urls import path, re_path, include
from rest_framework_simplejwt.views import (token_obtain_pair, token_refresh) # <---- DRF библиотека создает token обычный и refresh
# после кнопки post(создать)
# это 2 функции(не классы)

# token_obtain_pair, token_refresh - 2 функции представления(function based views)

# после ввода логина и пароля
# CREDENTIALS:
# 123@mail.ru
# 12345
# account

# 3 в pip list:

# djangorestframework           3.16.0
# djangorestframework_simplejwt 5.5.1
# drf-yasg                      1.21.10


from .views import (home_page_viewer, submit_viewer_NONE, submit_text, item_deleter, item_changer, delete_product,
                    create_product, update_product, products_json, get_products, create_product_api, update_product_api,
                    delete_product_api, login_page_viewer, register_page_viewer, logout_viewer, login_viewer,
                    register_viewer, account_viewer, protected_view, RegisterView, ProfileView)

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# TokenObtainPairView, TokenRefreshView - 2 класса представления(class based views)
# чтобы их показывать на странице через файл urls нужно писать TokenObtainPairView.as_view() или TokenRefreshView.as_view()

from rest_framework import permissions
from drf_yasg.views import get_schema_view # <------------------- swagger
from drf_yasg import openapi
from rest_framework.authtoken.views import obtain_auth_token

# drf_yasg - Django rest framework, Yet another swagger generator

# drf-yasg — это библиотека для Django REST Framework (DRF),
# которая позволяет автоматически генерировать документацию для вашего API в формате Swagger (OpenAPI)


# Создание переменной и к ней привязана функция с импорта
schema_view = get_schema_view(
    openapi.Info(
        title="Django_Temp", # <-------- название проекта
        default_version='v1', # <------- всегда v1
        description="API documentation for registration, login, and more", # <------- это будет показано на /swagger
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # path('path_name', function_name, name='func_name'),
    path('admin/', admin.site.urls),
    path('', home_page_viewer, name='home'),
    path('login/', login_page_viewer, name='login'),
    path('register/', register_page_viewer, name='register'),
    path('login_2/', login_viewer, name='login_2'),
    path('register_2/', register_viewer, name='register_2'),
    path('logout/', logout_viewer, name='logout'),
    # path('submit/', submit_text, name='submit'),
    path('delete/<int:item_id>/', item_deleter, name='delete'),
    path('change/<int:item_id>/', item_changer, name='change'),
    # CRUD
    path('product/create/', create_product, name='create_product'),
    # read
    path('product/update/<int:product_id>/', update_product, name='update_product'),
    path('product/delete/<int:product_id>/', delete_product, name='delete_product'),
    path('products_json/', products_json, name='products_json'),
    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger.yaml', schema_view.without_ui(cache_timeout=0), name='schema-yaml'),

    # 4 метода get, post, put, delete добавить через schema_view чтобы кнопки работали на swagger UI(/swagger)(interface)
    # 4 метода на DRF

    # GET
    path('api/products/', get_products, name='get_products'),

    # POST
    path('api/products/create/', create_product_api, name='create_product_api'),

    # PUT
    path('api/products/<int:product_id>/update/', update_product_api, name='update_product_api'),

    # DELETE
    path('api/products/<int:product_id>/delete/', delete_product_api, name='delete_product_api'),

    path('account/', account_viewer, name='account'),
    path('api/token/', token_obtain_pair, name='token_obtain_pair'), # <---- as.view() это если в views класс а не функция
    # path('api/token/', token_obtain_pair.as_view(), name='token_obtain_pair'), # <---- as.view() это если в views класс а не функция
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('protected/', protected_view, name='protected'),
    path('refresh/', token_refresh, name='refresh'),

    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'), # POST запрос
    path('auth/register/', RegisterView.as_view(), name='register'), # POST запрос
    path('profile_info/', ProfileView.as_view(), name='profile-info'), # GET запрос # класс из views
    # path('otp/check, '), # поля phone, code(sms)
    # смс приходит на номер которого нет
]
