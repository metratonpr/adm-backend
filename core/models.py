from __future__ import annotations

from django.db import models


class Empresa(models.Model):
    razao_social = models.CharField(max_length=255)
    nome_fantasia = models.CharField(max_length=255)
    cnpj = models.CharField(max_length=18, unique=True)
    inscricao_estadual = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    endereco = models.CharField(max_length=255, blank=True)
    cidade = models.CharField(max_length=120, blank=True)
    estado = models.CharField(max_length=2, blank=True)
    cep = models.CharField(max_length=10, blank=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"
        ordering = ("nome_fantasia",)

    def __str__(self) -> str:
        return self.nome_fantasia

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    @classmethod
    def get_default(cls) -> "Empresa":
        empresa = cls.objects.filter(ativo=True).first()
        if empresa:
            return empresa
        # Cria um registro padrão se ainda não existir nenhuma empresa.
        return cls.objects.create(
            razao_social="Empresa Padrao Ltda.",
            nome_fantasia="Empresa Padrao",
            cnpj="00.000.000/0000-00",
        )

    @classmethod
    def get_default_pk(cls) -> int:
        return cls.get_default().pk
