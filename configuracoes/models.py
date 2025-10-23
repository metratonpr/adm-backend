from django.db import models
import json
from decimal import Decimal


class Configuracao(models.Model):
    """
    Modelo para armazenar configurações do sistema.
    Permite externalizar valores hardcoded e tornar o sistema configurável.
    """
    TIPO_CHOICES = [
        ('STRING', 'Texto'),
        ('INTEGER', 'Número Inteiro'),
        ('DECIMAL', 'Número Decimal'),
        ('BOOLEAN', 'Verdadeiro/Falso'),
        ('JSON', 'JSON'),
    ]
    
    chave = models.CharField(max_length=255, unique=True, verbose_name='Chave')
    valor = models.TextField(verbose_name='Valor')
    tipo = models.CharField(
        max_length=10, 
        choices=TIPO_CHOICES, 
        default='STRING',
        verbose_name='Tipo'
    )
    descricao = models.TextField(blank=True, verbose_name='Descrição')
    grupo = models.CharField(
        max_length=50, 
        default='GERAL',
        verbose_name='Grupo',
        help_text='Agrupa configurações relacionadas (ex: FINANCEIRO, RH, ESTOQUE)'
    )
    
    class Meta:
        verbose_name = 'Configuração'
        verbose_name_plural = 'Configurações'
        ordering = ['grupo', 'chave']

    def __str__(self):
        return f"{self.chave} = {self.valor}"
    
    def get_valor(self):
        """
        Retorna o valor convertido para o tipo correto.
        """
        if self.tipo == 'INTEGER':
            return int(self.valor)
        elif self.tipo == 'DECIMAL':
            return Decimal(self.valor)
        elif self.tipo == 'BOOLEAN':
            return self.valor.lower() in ['true', '1', 'sim', 'yes']
        elif self.tipo == 'JSON':
            return json.loads(self.valor)
        return self.valor


def get_config(chave: str, default=None):
    """
    Função helper para obter configurações do sistema.
    
    Args:
        chave: Chave da configuração
        default: Valor padrão caso a configuração não exista
        
    Returns:
        Valor da configuração convertido para o tipo correto
        
    Example:
        >>> get_config('deposito_padrao_id', 1)
        1
        >>> get_config('inss_aliquota_padrao', Decimal('11.0'))
        Decimal('11.0')
    """
    try:
        config = Configuracao.objects.get(chave=chave)
        return config.get_valor()
    except Configuracao.DoesNotExist:
        return default

