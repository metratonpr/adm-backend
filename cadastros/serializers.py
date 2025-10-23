from rest_framework import serializers

from .models import (
    PlanoDeContas,
    CentroCusto,
    Cliente,
    Fornecedor,
    Transportadora,
    CategoriaProduto,
    Produto,
    ComposicaoProduto,
    AnaliseCredito,
    Servico,
    FonteLead,
    EtapaOportunidade,
    SetorAtividade,
    CategoriaPessoa,
    PessoaCadastro,
)


class PlanoDeContasSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanoDeContas
        fields = '__all__'


class CentroCustoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CentroCusto
        fields = '__all__'


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class FornecedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fornecedor
        fields = '__all__'


class TransportadoraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transportadora
        fields = '__all__'


class CategoriaProdutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaProduto
        fields = '__all__'


class ProdutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produto
        fields = '__all__'


class ComposicaoProdutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComposicaoProduto
        fields = '__all__'


class AnaliseCreditoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnaliseCredito
        fields = '__all__'


class ServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = '__all__'


class FonteLeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = FonteLead
        fields = '__all__'


class EtapaOportunidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EtapaOportunidade
        fields = '__all__'


class SetorAtividadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SetorAtividade
        fields = '__all__'


class CategoriaPessoaSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaPessoa
        fields = '__all__'


class PessoaCadastroSerializer(serializers.ModelSerializer):
    class Meta:
        model = PessoaCadastro
        fields = '__all__'
