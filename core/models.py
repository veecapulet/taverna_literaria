from django.db import models

class Livro(models.Model):
    codigo = models.CharField(max_length=6, unique=True)
    titulo = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    categoria = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13,blank=True,null=True)
    quantidade_total = models.PositiveIntegerField(default=1)
    quantidade_disponivel = models.PositiveIntegerField(default=1)

    url_capa = models.URLField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.titulo


