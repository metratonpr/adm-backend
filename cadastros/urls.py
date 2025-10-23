from rest_framework.routers import DefaultRouter
from .views import (
    PlanoDeContasViewSet,
    CentroCustoViewSet,
    ClienteViewSet,
    FornecedorViewSet,
    TransportadoraViewSet,
    CategoriaProdutoViewSet,
    ProdutoViewSet,
    ComposicaoProdutoViewSet,
    AnaliseCreditoViewSet,
    ServicoViewSet,
    FonteLeadViewSet,
    EtapaOportunidadeViewSet,
    SetorAtividadeViewSet,
    CategoriaPessoaViewSet,
    PessoaCadastroViewSet,
)

router = DefaultRouter()
router.register(r'planos-contas', PlanoDeContasViewSet, basename='planos-contas')
router.register(r'centros-custo', CentroCustoViewSet, basename='centros-custo')
router.register(r'clientes', ClienteViewSet, basename='clientes')
router.register(r'fornecedores', FornecedorViewSet, basename='fornecedores')
router.register(r'transportadoras', TransportadoraViewSet, basename='transportadoras')
router.register(r'categorias-produto', CategoriaProdutoViewSet, basename='categorias-produto')
router.register(r'produtos', ProdutoViewSet, basename='produtos')
router.register(r'composicoes', ComposicaoProdutoViewSet, basename='composicoes')
router.register(r'analises-credito', AnaliseCreditoViewSet, basename='analises-credito')
router.register(r'servicos', ServicoViewSet, basename='servicos')
router.register(r'fontes-lead', FonteLeadViewSet, basename='fontes-lead')
router.register(r'etapas-oportunidade', EtapaOportunidadeViewSet, basename='etapas-oportunidade')
router.register(r'setores-atividade', SetorAtividadeViewSet, basename='setores-atividade')
router.register(r'categorias-pessoa', CategoriaPessoaViewSet, basename='categorias-pessoa')
router.register(r'pessoas', PessoaCadastroViewSet, basename='pessoas')

urlpatterns = router.urls
