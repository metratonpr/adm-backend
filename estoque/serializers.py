from rest_framework import serializers

from .models import Produto


class ProdutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produto
        fields = ['id', 'sku', 'nome', 'descricao', 'preco', 'quantidade', 'ativo', 'criado_em']

