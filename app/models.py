from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class CustomUser(AbstractUser):
    fio = models.CharField(max_length=255, verbose_name="ФИО")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона")
    birth_date = models.DateField(verbose_name="Дата рождения")

class Application(models.Model):
    TRANSPORT_CHOICES = [
            ('boat', 'Катер'),
            ('liner', 'Круизный лайнер'),
            ('yacht', 'Яхта'),
    ]

    PAYMENT_CHOICES = [
            ('cash', 'Наличные'),
            ('card', 'Банковская карта'),
            ('online', 'Онлайн-оплата'),
    ]

            
    STATUS_CHOICES = [
            ('new', 'Новая'),
            ('in_progress', 'Идет обучение'),
            ('done', 'Обучение завершено'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )

    transport = models.CharField(
        max_length=20,
        choices=TRANSPORT_CHOICES,
        verbose_name="Вид транспорта"
    )

    start_date = models.DateField(verbose_name="Дата старта")

    payment = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        verbose_name="Способ оплаты"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name="Статус"
    )
    
    def __str__(self):
        return self.user.fio