# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    text = models.CharField(max_length=40)

    def __str__(self):
        return self.text[:50]  # возвращает первые 50 символов

class Product(models.Model):
    # name = models.TextField() # было
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    # ForeignKey значит 1 пользователь может иметь много продуктов
    # on_delete=models.CASCADE означает - если пользователь удаляется, удаляются и продукты
    name = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='imgs/', null=True, blank=True)
    added_date = models.DateField(null=True, blank=True, auto_now_add=True)
    # auto_now_add: Если установить auto_now_add=True, то поле будет автоматически заполняться
    # только при создании объекта (и не изменится при последующих обновлениях).

    # auto_now: Если установить auto_now=True, то при каждом сохранении объекта в базе данных поле будет
    # автоматически устанавливать текущую дату

    # ImageField() - если пользователь сам загружает изображения, или через админ панель загружает админ
    # joined_date = models.DateField(null=True) показывает дату

    # models.DateTimeField = показывает дата + время(models.DateField показывает только дату)
    # models.DateTimeField(default=timezone.now) - сохраняет дату и время

    # models.DecimalField(max_digits=10, decimal_places=2)
    # max_digits=10 - 10 цифр в целом(до и после запятой)
    # decimal_places=2 - 2 цифры после запятой

    def __str__(self):
        return self.name

    # TextField() = textarea HTML(Большое поле для ввода текста, max_length не требуется)
    # CharField(max_length=100) = короткий текст для названия(max_length обязательно)

    # Декоратор — это функция, которая принимает другую функцию и возвращает новую функцию(или объект с вызовом).
    # @ - это декоратор(функция которая принимает другую функцию в себя)
    # cls - это класс(вместо self метод принимает сам класс а не объект)

    @classmethod
    def create(cls, name, price):
        return cls.objects.create(name=name, price=price)

    @classmethod
    def read_all(cls):
        return cls.objects.all()

    def update_product(self, name=None, price=None):
        if name:
            self.name = name
        if price is not None:
            self.price = price
        self.save()

    def delete_product(self):
        self.delete()
