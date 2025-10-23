from django.contrib import admin
from .models import Configuracao


@admin.register(Configuracao)
class ConfiguracaoAdmin(admin.ModelAdmin):
    list_display = ("id", "chave", "grupo", "tipo")
    search_fields = ("chave", "grupo")
    list_filter = ("grupo", "tipo")

