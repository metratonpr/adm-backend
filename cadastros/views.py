from rest_framework import viewsets

from core.permissions import RolePermission, ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF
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
from .serializers import (
    PlanoDeContasSerializer,
    CentroCustoSerializer,
    ClienteSerializer,
    FornecedorSerializer,
    TransportadoraSerializer,
    CategoriaProdutoSerializer,
    ProdutoSerializer,
    ComposicaoProdutoSerializer,
    AnaliseCreditoSerializer,
    ServicoSerializer,
    FonteLeadSerializer,
    EtapaOportunidadeSerializer,
    SetorAtividadeSerializer,
    CategoriaPessoaSerializer,
    PessoaCadastroSerializer,
)


class BaseACLViewSet(viewsets.ModelViewSet):
    permission_classes = [RolePermission]
    permission_groups = {
        'GET': {ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF},
        'POST': {ROLE_ADMIN, ROLE_MANAGER},
        'PUT': {ROLE_ADMIN, ROLE_MANAGER},
        'PATCH': {ROLE_ADMIN, ROLE_MANAGER},
        'DELETE': {ROLE_ADMIN},
    }


class PlanoDeContasViewSet(BaseACLViewSet):
    queryset = PlanoDeContas.objects.all()
    serializer_class = PlanoDeContasSerializer


class CentroCustoViewSet(BaseACLViewSet):
    queryset = CentroCusto.objects.all()
    serializer_class = CentroCustoSerializer


class ClienteViewSet(BaseACLViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class FornecedorViewSet(BaseACLViewSet):
    queryset = Fornecedor.objects.all()
    serializer_class = FornecedorSerializer


class TransportadoraViewSet(BaseACLViewSet):
    queryset = Transportadora.objects.all()
    serializer_class = TransportadoraSerializer


class CategoriaProdutoViewSet(BaseACLViewSet):
    queryset = CategoriaProduto.objects.all()
    serializer_class = CategoriaProdutoSerializer


class ProdutoViewSet(BaseACLViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer


class ComposicaoProdutoViewSet(BaseACLViewSet):
    queryset = ComposicaoProduto.objects.all()
    serializer_class = ComposicaoProdutoSerializer


class AnaliseCreditoViewSet(BaseACLViewSet):
    queryset = AnaliseCredito.objects.select_related('cliente').all()
    serializer_class = AnaliseCreditoSerializer


class ServicoViewSet(BaseACLViewSet):
    queryset = Servico.objects.all()
    serializer_class = ServicoSerializer


class FonteLeadViewSet(BaseACLViewSet):
    queryset = FonteLead.objects.all()
    serializer_class = FonteLeadSerializer


class EtapaOportunidadeViewSet(BaseACLViewSet):
    queryset = EtapaOportunidade.objects.all()
    serializer_class = EtapaOportunidadeSerializer


class SetorAtividadeViewSet(BaseACLViewSet):
    queryset = SetorAtividade.objects.all()
    serializer_class = SetorAtividadeSerializer


class CategoriaPessoaViewSet(BaseACLViewSet):
    queryset = CategoriaPessoa.objects.all()
    serializer_class = CategoriaPessoaSerializer


class PessoaCadastroViewSet(BaseACLViewSet):
    queryset = PessoaCadastro.objects.all()
    serializer_class = PessoaCadastroSerializer
