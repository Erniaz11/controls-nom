from django.db import models


class SiteSettings(models.Model):
    phone = models.CharField(max_length=50,verbose_name='Телефон')
    email = models.EmailField(max_length=255, verbose_name='Электронная почта')
    address = models.CharField(max_length=255, verbose_name='Адрес')
    instagram = models.URLField(
        "Instagram",
        blank=True,
        null=True
    )

    telegram = models.URLField(
        "Telegram",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return "Настройки сайта"


class SiteStats(models.Model):
    years = models.IntegerField(default=15, verbose_name='Лет на рынке')
    cars = models.IntegerField(default=200, verbose_name='Количество автомобилей')
    clients = models.IntegerField(default=4800, verbose_name='Количество клиентов')

    def __str__(self):
        return "Статистика сайта"
    
    class Meta:
        verbose_name = "Статистика сайта"
        verbose_name_plural = "Статистика сайта"
# Create your models here.
