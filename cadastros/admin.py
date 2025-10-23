from django.contrib import admin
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


@admin.register(PlanoDeContas)
class PlanoDeContasAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nome", "tipo", "analitica", "parent")
    search_fields = ("codigo", "nome")


@admin.register(CentroCusto)
class CentroCustoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nome")
    search_fields = ("codigo", "nome")


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cnpj_cpf", "email", "status_credito", "limite_credito", "limite_disponivel")
    search_fields = ("nome", "cnpj_cpf", "email")
    list_filter = ("status_credito",)


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cnpj_cpf", "ramo_atividade")
    search_fields = ("nome", "cnpj_cpf", "ramo_atividade")


@admin.register(Transportadora)
class TransportadoraAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cnpj_cpf", "rntc")
    search_fields = ("nome", "cnpj_cpf", "rntc")


@admin.register(CategoriaProduto)
class CategoriaProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "parent")
    search_fields = ("nome",)


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "sku", "descricao", "preco_venda", "ativo")
    search_fields = ("sku", "descricao", "codigo_barras")
    list_filter = ("ativo", "categoria")


@admin.register(ComposicaoProduto)
class ComposicaoProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "produto", "componente", "quantidade")
    search_fields = ("produto__descricao", "componente__descricao")


@admin.register(AnaliseCredito)
class AnaliseCreditoAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "score", "status", "limite_sugerido")
    list_filter = ("status",)
    search_fields = ("cliente__nome",)


@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "preco_padrao")
    search_fields = ("nome",)


@admin.register(FonteLead)
class FonteLeadAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)


@admin.register(EtapaOportunidade)
class EtapaOportunidadeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "ordem")
    search_fields = ("nome",)


@admin.register(SetorAtividade)
class SetorAtividadeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)


@admin.register(CategoriaPessoa)
class CategoriaPessoaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)


@admin.register(PessoaCadastro)
class PessoaCadastroAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "tipo", "cnpj_cpf")
    search_fields = ("nome", "cnpj_cpf")

# Register your models here.
