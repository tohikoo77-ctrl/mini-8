from tokenize import group

from django.db import models
from user_models import User


class NewsType(models.Model):
    name = models.CharField(max_length=100, verbose_name="Turi")

    def __str__(self):
        return self.name


class New(models.Model):
    title = models.CharField(max_length=300, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="To'liq matn")
    short_desc = models.CharField(max_length=500, verbose_name="Qisqacha tavsif")
    image = models.ImageField(upload_to="news/main/",null=True,blank=True,verbose_name="Asosiy rasm")
    new_type = models.ForeignKey(NewsType,on_delete=models.CASCADE,related_name="news",verbose_name="Yangi turi")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True,verbose_name="Oxirgi yangilanish vaqti")

    def __str__(self):
        return self.title
 

class NewsImage(models.Model):
    news = models.ForeignKey(New,on_delete=models.CASCADE,related_name="extra_images",  verbose_name="Yangi")
    image = models.ImageField(upload_to="news/extra/",verbose_name="Qo'shimcha rasm")

    def __str__(self):
        return f"Rasm: {self.news.title}"
    

class NewsComment(models.Model):
    news = models.ForeignKey(New, on_delete=models.CASCADE, related_name="comments", verbose_name="Yangi")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="news_comments", verbose_name="Muallif")
    content = models.TextField(verbose_name="Izoh matni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    def __str__(self):
        return f"{self.author.username} - {self.news.title}"
   

   
class Obunachilar(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email manzil")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Obuna bo'lgan vaqt")

    def __str__(self):
        return self.email