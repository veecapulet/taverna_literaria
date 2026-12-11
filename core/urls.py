from django.urls import path
from . import views
from .views import ImportarDadosView

urlpatterns = [
    path(route='', view=views.inicio, name='inicio'),
    path(route='emprestimos/', view=views.emprestimos, name='emprestimos'),
    path(route='cliente/novo/', view=views.cadastrar_cliente, name='cadastrar_cliente'),
    path(route='emprestimo/novo/', view=views.emprestimo_novo, name='emprestimo_novo'),
    path(route='catalogo/', view=views.catalogo, name='catalogo'),
    path(route='catalogo/novo/', view=views.livro_novo, name='livro_novo'),
    path(route='catalogo/<str:codigo>/editar/', view=views.livro_editar, name='livro_editar'),
    path(route='catalogo/<str:codigo>/excluir/', view=views.livro_excluir, name='livro_excluir'),

    path('importar/',ImportarDadosView.as_view(),name='importar'),
]
