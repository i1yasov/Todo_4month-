from django.db import models

from django.contrib.auth.models import User

class Task(models.Model):
  
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    
  
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    

    completed = models.BooleanField(default=False, verbose_name="Выполнено")
    
 
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")

   
    def __str__(self):
        return self.title