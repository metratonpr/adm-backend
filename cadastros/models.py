from __future__ import annotations

from django.db import models
from django.utils import timezone


class PlanoDeContas(models.Model):
    TIPO_CONTA_CHOICES = [("R", "Receita"), ("D", "Despesa")]

    codigo = models.CharField(max_length=20, unique=True, help_text="Ex: 3.1.1.01")
    nome = models.CharField(
        max_length=100,
        help_text="Ex: Receita de Vendas, Despesa com Salarios",
    )
    tipo = models.CharField(max_length=1, choices=TIPO_CONTA_CHOICES)
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="filhos"
    )
    analitica = models.BooleanField(default=True, help_text="Se é conta analítica (lançável)")

    def __str__(self) -> str:
        return f"{self.codigo} - {self.nome}"

    class Meta:
        ordering = ("codigo",)


class CentroCusto(models.Model):
    codigo = models.CharField(max_length=20, unique=True, help_text="Ex: 1.01, 2.01")
    nome = models.CharField(
        max_length=100,
        help_text="Ex: Vendas, Administrativo, Producao",
    )

    def __str__(self) -> str:
        return f"{self.codigo} - {self.nome}"


class Pessoa(models.Model):
    nome = models.CharField(max_length=255)
    cnpj_cpf = models.CharField(max_length=18, unique=True, null=True, blank=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)

    # Endereco
    logradouro = models.CharField(max_length=255, blank=True)
    numero = models.CharField(max_length=20, blank=True)
    complemento = models.CharField(max_length=100, blank=True)
    bairro = models.CharField(max_length=100, blank=True)
    cidade = models.CharField(max_length=100, blank=True)
    uf = models.CharField(max_length=2, blank=True)
    cep = models.CharField(max_length=9, blank=True)

    class Meta:
        abstract = True


class Cliente(Pessoa):
    STATUS_CREDITO_CHOICES = [
        ("PRE_ANALISE", "Pre-analise"),
        ("ATIVO", "Ativo"),
        ("BLOQUEADO", "Bloqueado"),
    ]

    data_cadastro = models.DateField(default=timezone.now)
    status_credito = models.CharField(
        max_length=20,
        choices=STATUS_CREDITO_CHOICES,
        default="PRE_ANALISE",
    )
    limite_credito = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    limite_disponivel = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self) -> str:
        return self.nome

    def save(self, *args, **kwargs):
        if self.limite_disponivel > self.limite_credito:
            self.limite_disponivel = self.limite_credito
        if self.limite_disponivel < 0:
            self.limite_disponivel = 0
        super().save(*args, **kwargs)


class Fornecedor(Pessoa):
    ramo_atividade = models.CharField(max_length=100, blank=True)

    def __str__(self) -> str:
        return self.nome


class Transportadora(Pessoa):
    rntc = models.CharField(
        max_length=20, blank=True, help_text="Registro Nacional de Transportadores Rodoviários de Carga"
    )

    class Meta:
        verbose_name = "Transportadora"
        verbose_name_plural = "Transportadoras"

    def __str__(self):
        return self.nome


class Produto(models.Model):
    ORIGEM_CHOICES = [
        ("0", "Nacional"),
        ("1", "Estrangeira - Importacao direta"),
        ("2", "Estrangeira - Mercado interno"),
        ("3", "Nacional - Conteudo importacao > 40%"),
        ("4", "Nacional - Producao basica"),
        ("5", "Nacional - Conteudo importacao <= 40%"),
        ("6", "Estrangeira - Importacao direta sem similar"),
        ("7", "Estrangeira - Adquirida mercado interno sem similar"),
        ("8", "Nacional - Conteudo importacao > 70%"),
        ("9", "Nacional - Conteudo importacao <= 70%"),
    ]

    categoria = models.ForeignKey(
        "CategoriaProduto",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="produtos",
    )
    sku = models.CharField(max_length=50, unique=True, blank=True, null=True)
    codigo_barras = models.CharField(max_length=50, unique=True, blank=True, null=True)
    descricao = models.CharField(max_length=255)
    descricao_fiscal = models.CharField(max_length=255, blank=True)
    ncm = models.CharField(max_length=10, blank=True)
    cest = models.CharField(max_length=9, blank=True)
    origem = models.CharField(max_length=1, choices=ORIGEM_CHOICES, default="0")
    preco_custo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    preco_venda = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    unidade = models.CharField(max_length=10, default="UN")
    peso_liquido = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    peso_bruto = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    ativo = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.descricao


class ComposicaoProduto(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name="componentes")
    componente = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name="utilizado_em")
    quantidade = models.DecimalField(max_digits=10, decimal_places=3, default=1)

    class Meta:
        unique_together = ("produto", "componente")
        verbose_name = "Composição de Produto"
        verbose_name_plural = "Composições de Produto"

    def __str__(self) -> str:
        return f"{self.quantidade} x {self.componente.descricao} -> {self.produto.descricao}"


class AnaliseCredito(models.Model):
    STATUS_ANALISE_CHOICES = [
        ("APROVADO", "Aprovado"),
        ("REPROVADO", "Reprovado"),
        ("RESTRICAO", "Aprovado com restricao"),
    ]

    cliente = models.ForeignKey(
        Cliente, on_delete=models.CASCADE, related_name="analises_credito"
    )
    data_analise = models.DateTimeField(auto_now_add=True)
    score = models.PositiveIntegerField()
    limite_sugerido = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(
        max_length=20,
        choices=STATUS_ANALISE_CHOICES,
        default="APROVADO",
    )
    exigencia_sinal = models.BooleanField(default=False)
    observacoes = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"Analise {self.id} - {self.cliente.nome} ({self.status})"


class CategoriaProduto(models.Model):
    nome = models.CharField(max_length=120)
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="filhos"
    )
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name = "Categoria de Produto"
        verbose_name_plural = "Categorias de Produtos"
        ordering = ("nome",)

    def __str__(self) -> str:
        return f"{self.parent} > {self.nome}" if self.parent else self.nome


class Servico(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField(blank=True)
    preco_padrao = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.nome


class FonteLead(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome


class EtapaOportunidade(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordem"]

    def __str__(self):
        return self.nome


class SetorAtividade(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome


class CategoriaPessoa(models.Model):
    nome = models.CharField(max_length=120)

    class Meta:
        verbose_name = "Categoria de Pessoa"
        verbose_name_plural = "Categorias de Pessoas"
        ordering = ("nome",)

    def __str__(self) -> str:
        return self.nome


class PessoaCadastro(Pessoa):
    TIPO_CHOICES = [
        ("F", "Pessoa Fisica"),
        ("J", "Pessoa Juridica"),
    ]

    tipo = models.CharField(max_length=1, choices=TIPO_CHOICES, default="F")
    razao_social = models.CharField(max_length=255, blank=True)
    inscricao_estadual = models.CharField(max_length=20, blank=True)
    categorias = models.ManyToManyField(
        CategoriaPessoa, blank=True, related_name="pessoas"
    )

    class Meta:
        verbose_name = "Pessoa (Cadastro Unificado)"
        verbose_name_plural = "Pessoas (Cadastro Unificado)"
        ordering = ("nome",)

    def __str__(self) -> str:
        if self.tipo == "J" and self.razao_social:
            return f"{self.nome} / {self.razao_social}"
        return self.nome

# Create your models here.
