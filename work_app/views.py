# from lib2to3.fixes.fix_input import context
# from xml.sax import parse
# from xml.sax import parse

from django.shortcuts import render, redirect, get_object_or_404, HttpResponse
from rest_framework.views import APIView

from .models import Item
from .models import Product
from .serializers import RegisterSerializer, UserProfileSerializer # <--------
from django.contrib.auth import logout, login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
import json


# DRF(Django rest framework(library))
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, generics, permissions
from .serializers import ProductSerializer

# Create your views here.

# def home_page_viewer(request):
#     # Обрабатываем POST-запрос при добавлении нового элемента
#     if request.method == 'POST':
#         user_text = request.POST.get('user_text')
#         if user_text:
#             new_item = Item(text=user_text)
#             new_item.save()
#
#     items = Item.objects.all()
#
#     return render(request, 'index.html', {'items': items})

# V2
def home_page_viewer(request):
    if request.method == 'POST':
        user_text = request.POST.get('user_text')
        if user_text:
            Item.objects.create(text=user_text)

    items = Item.objects.all()
    products = Product.objects.all()

    return render(request, 'index.html', {
        'items': items,
        'products': products,
    })

# не используется
def submit_viewer_NONE(request):
    if request.method == 'POST':
        pass
    return render(request, 'index.html', context={})

# не используется
def submit_text(request):
    if request.method == 'POST':
        # Получаем введенный текст из формы
        user_text = request.POST.get('user_text')

        if user_text:
            # Сохраняем текст в базе данных
            new_item = Item(text=user_text)
            new_item.save()

    # Получаем все сохраненные элементы
    items = Item.objects.all()

    # Отправляем их на страницу
    return render(request, 'index.html', {'items': items})


def login_page_viewer(request):
    return render(request,'login.html', context={})


def register_page_viewer(request):
    return render(request, 'register.html', context={})


def item_deleter(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    item.delete()
    return redirect('home')

# Не работает
# def item_changer(request, item_id):
#     item = get_object_or_404(Item, id=item_id)
#
#     # Для примера используем значение, переданное через форму (request.POST)
#     new_name = request.POST.get('new_name')
#
#     # Если новое имя было передано, обновляем его
#     if new_name:
#         item.name = new_name
#         item.save()  # Сохраняем изменения в базе данных
#
#     # Перенаправляем на главную страницу (или можно на страницу товара, если нужно)
#     return redirect('home')

def item_changer(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        new_name = request.POST.get('new_name')
        if new_name:
            item.text = new_name
            item.save()

    return redirect('home')

# ------------------------------------------------------------------------------------------------------
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('home')

def update_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')

        if name:
            product.name = name
        if price:
            product.price = price

        product.save()

    return redirect('home')

def create_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')

        if name and price:
            Product.objects.create(name=name, price=price)

    return redirect('home')

# не работает

# def data_parser(request):
#     if request.method == 'GET':
#         items = Item.objects.all()
#         products = Product.objects.all()
#
#         parsed_items =  parse(items)
#         parsed_products = parse(products)
#
#     # return render(request, 'index.html', context={
#     #     # 'items': items,
#     #     # 'products': products,
#     #     parsed_items,
#     #     parsed_products
#     # })


# JsonResponse автоматически сериализует Python-объекты в JSON.
# safe=False нужно, чтобы вернуть список(массив) (по умолчанию JsonResponse ждёт словарь).

def products_json(request):
    products = Product.objects.all().values('id', 'name', 'price')  # QuerySet словарей
    data = list(products) # Преобразуем QuerySet в список словарей

    # не работает
    # json_data = json.dumps(data, indent=4)  # Преобразуем в JSON строку с отступами

    # не работает
    # return JsonResponse(data, safe=False) # Возвращаем JSON
    return render(request, 'index.html', context={'json_data': data})

@api_view(['GET'])
def my_api_view(request):
    return Response({'message': 'Привет'})


@api_view(['GET'])
def get_products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_product_api(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_product_api(request, product_id):
    product = Product.objects.get(id=product_id)
    serializer = ProductSerializer(product, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_product_api(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

def logout_viewer(request):
    logout(request)
    return redirect('login')

# ????????????????????????????
def login_viewer(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Неверный логин или пароль')
            return redirect('login')

    return redirect('home')
    # return render(request, 'index.html', context={})

def register_viewer(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        # password_confirmation = request.POST['password_confirmation']

    # if password != password_confirmation:
    #     messages.error(request, "Пароли не совпадают.")
    #     return redirect('register')

    if User.objects.filter(username=username).exists():
        messages.error(request, "Пользователь с таким именем уже существует.")
        return redirect('register')

    user = User.objects.create_user(username=username, password=password)
    login(request, user)  # Логиним нового пользователя
    # return redirect('home')
    return render(request, 'index.html')  # Если GET-запрос, отображаем форму регистрации


def account_viewer(request):
    return render(request, 'account.html', context={})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def protected_view(request):
    return Response({'message': f'Hello, {request.user.username}!'})

# class protectedView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def get(self, request):
#         return Response({'message': f'Hello, {request.user.username}!'})


# Регистрация
class RegisterView(generics.CreateAPIView):
    userDates = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


# Профиль
class ProfileView(APIView):
    permissionAuth = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
