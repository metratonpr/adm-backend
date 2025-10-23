from django.contrib import admin
from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "sku", "nome", "preco", "quantidade", "ativo", "criado_em")
    search_fields = ("sku", "nome")
    list_filter = ("ativo",)

# Register your models here.
