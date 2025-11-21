# Register your models here.

# в админ панели можно отображать переменные из класса из models.py через второй класс в admin.py
# admin.site.register(models_class, admin_class)

from django.contrib import admin
from .models import Item
from .models import Product

admin.site.register(Item)
# admin.site.register(Product)

# после создания второго класса в admin.py в админ панели будут отображаться параметры(переменные) класса из models.py(обычного класса)
# переменные должны быть те же самые как из обычного класса

# ---------------------------------------------------------------------------------------------------------------------------------------
# шаблон

# class AdminClass(admin.ModelAdmin):
#     list_display = ('variable_1', 'variable_2', 'variable_3')
#
# admin.site.register(ModelsClass, AdminClass)
# ---------------------------------------------------------------------------------------------------------------------------------------

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'user_name', 'added_date')

    def user_name(self, obj):
        if obj.user:
            return obj.user.username
        else:
            return '-'
    user_name.short_description = 'User'

    def save_model(self, request, obj, form, change):
        if not obj.user:
            obj.user = request.user
        super().save_model(request, obj, form, change)


# admin.site.unregister(Product)
admin.site.register(Product, ProductAdmin)

# admin.site.register() может принимать 1 или 2 аргумента:
# Если передать один аргумент — это модель, которая регистрируется с настройками по умолчанию.
# Если передать два аргумента — первый — модель, второй — класс админки для этой модели.

# В list_display ты добавляешь user_name — это не поле модели, а метод класса ProductAdmin.
# Метод user_name(self, obj) получает объект продукта и возвращает username связанного пользователя.
# Атрибут short_description задаёт заголовок столбца в таблице админки.

# Вместо класса ProductAdmin это:

# 2

# class ProductAdmin(admin.ModelAdmin):
#     exclude = ('user',)  # скрыть поле из формы
#
#     def save_model(self, request, obj, form, change):
#         if not obj.user:
#             obj.user = request.user
#         super().save_model(request, obj, form, change)

# ---------------------------------------------------------------

# 1

# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('name', 'price', 'user_name')
#
#     def user_name(self, obj):
#         if obj.user:
#             return obj.user.username # возвращение имени пользователя
#         else:
#             return '-'
#     user_name.short_description = 'User' # имя колонки в админ панели
#
#     def save_model(self, request, obj, form, change):
#         if not obj.user:
#             obj.user = request.user
#         super().save_model(request, obj, form, change)
