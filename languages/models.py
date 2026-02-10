from django.db import models

class ProgLanguages(models.Model):
    title = models.CharField(max_length=100, verbose_name="Укажите язык програмирование")
    description = models.TextField(verbose_name="укажите описание языка")
    image = models.ImageField(upload_to="progPhoto/", verbose_name="загрузите фото")
    created_date_lag = models.PositiveIntegerField(verbose_name="год создание языка програмирование", blank=True)
    viki_url = models.URLField(verbose_name="вставьте ссылку из википедия",null=True)
    file_python = models.FileField(upload_to="files/", verbose_name="загрузите файл",null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "язык програмирование"
        verbose_name_plural = "языки програмирование"
