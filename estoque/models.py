from django.db import models


class Produto(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    nome = models.CharField(max_length=150)
    descricao = models.TextField(blank=True, default="")
    preco = models.DecimalField(max_digits=12, decimal_places=2)
    quantidade = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]

    def __str__(self) -> str:
        return f"{self.sku} - {self.nome}"

# Create your models here.
