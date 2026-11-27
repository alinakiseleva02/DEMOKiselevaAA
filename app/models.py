from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.validators import RegexValidator, MinValueValidator

class UserWithPhone(AbstractUser):
    first_name = models.CharField('Имя', max_length=150)
    last_name = models.CharField('Фамилия', max_length=150)
    birth_date = models.DateField('Дата рождения') 
    email = models.EmailField('E-mail', unique=True)
    phone = models.CharField(
        "Контактный телефон",
        max_length=20, 
        validators=[
            RegexValidator(
                r'^(\+7|8)\s?\(\d{3}\)\s?\d{3}-\d{2}-\d{2}$',
            )
        ]
    )

    REQUIRED_FIELDS = ['first_name', 'last_name', 'email', 'phone', 'birth_date']

class Service(models.Model):
    name = models.CharField('Название услуги', max_length=255)
    price = models.DecimalField(
        'Цена', 
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)]
    )
    image = models.ImageField('Изображение', upload_to='services/', blank=True, null=True)
    duration = models.CharField('Длительность', max_length=50)

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'

    def __str__(self):
        return f"{self.name} @ {self.price}"

class Request(models.Model):
    STATUS_CHOICES = [
        (0, 'Новая'),
        (1, 'Идет обучение'),
        (2, 'Обучение завершено'),
    ]
    PAYMENT_CHOICES = [
        ('card', 'Картой онлайн'),
        ('cash', 'Наличными в офисе'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Пользователь')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name='Услуга')
    start_date = models.DateField('Дата старта занятий')
    payment_method = models.CharField('Способ оплаты', max_length=10, choices=PAYMENT_CHOICES, default='card')
    status = models.IntegerField('Статус заявки', choices=STATUS_CHOICES, default=0)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        
    def __str__(self):
        return f"Заявка #{self.id} - {self.user.username}"

class Review(models.Model):
    request = models.OneToOneField(Request, on_delete=models.CASCADE, verbose_name='Заявка')
    text = models.TextField('Текст отзыва')
    created_at = models.DateTimeField('Дата отзыва', auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'

    def __str__(self):
        return f"Отзыв к заявке #{self.request.id}"