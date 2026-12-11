from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest
import requests
from .models import Livro
from .forms import LivroForm, ImportarDadosForm
import pandas as pd
from django.views import View

#=========================================================#

def inicio (request:HttpRequest):
    livros = Livro.objects.all()

    contexto = {
    "livros": livros,
    }
    return render (request, "core/inicio.html", contexto)

#=========================================================#

def catalogo(request):

    livros = Livro.objects.all()

    contexto = {
        "livros": livros
    }

    return render(
        request,
        "core/catalogo.html",
        contexto
    )

#=========================================================#

def cadastrar_cliente (request:HttpRequest):

    contexto = {}

    return render (request, "core/cadastrar_cliente.html", contexto)

#=========================================================#

def livro_editar (request, codigo):
    livro = get_object_or_404(Livro, codigo=codigo)

    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)

        if form.is_valid():
            form.save()
            return redirect('catalogo')
    else:
        form = LivroForm(instance=livro)

    return render(
        request,
        'core/livro_editar.html',
        {
            'form': form,
            'livro': livro
        }
    )

#=========================================================#

def livro_excluir(request, codigo):

    livro = get_object_or_404(
        Livro,
        codigo=codigo
    )

    if request.method == "POST":
        livro.delete()
        return redirect('catalogo')

    return render(
        request,
        'core/livro_excluir.html',
        {'livro': livro}
    )

#=========================================================#

def livro_novo(request):

    if request.method == "POST":
        form = LivroForm(request.POST)

        if form.is_valid():

            livro = form.save(commit=False)

            if livro.isbn:
                livro.url_capa = buscar_capa_openlibrary(
                    livro.isbn
                )

            livro.save()

            return redirect("catalogo")

    else:
        form = LivroForm()

    return render(
        request,
        "core/livro_novo.html",
        {"form": form}
    )

#=========================================================#

def emprestimo_novo (request:HttpRequest):

    contexto = {}

    return render (request, "core/emprestimo_novo.html", contexto)

#=========================================================#

def emprestimos (request:HttpRequest):

    contexto = {}

    return render (request, "core/emprestimos.html", contexto)

#=========================================================#

class ImportarDadosView(View):

    template_name = 'core/importar.html'

    def get(self, request):

        livros = Livro.objects.all()

        form = ImportarDadosForm()

        return render(
            request,
            self.template_name,
            {
                'form': form,
                'livros': livros
            }
        )
            
    def post(self, request):
        form = ImportarDadosForm(request.POST, request.FILES)

        if form.is_valid():
            arquivo = request.FILES['arquivo']

            # Lê o Excel
            df = pd.read_excel(arquivo)

            # Percorre as linhas do Excel
            for _, row in df.iterrows():
                self.criar_livro(row)

            return redirect('importar')

        return render(request, self.template_name, {'form': form})

    def criar_livro(self, row):

        isbn = str(row["isbn"]).strip()

        capa = buscar_capa_openlibrary(isbn)

        Livro.objects.get_or_create(
            codigo=str(row["codigo"]),
            defaults={
                "titulo": row["titulo"],
                "autor": row["autor"],
                "categoria": row["categoria"],
                "isbn": isbn,
                "url_capa": capa,
            }
        )

#=========================================================#

def buscar_capa_openlibrary(isbn):
    try:
        isbn = str(isbn).strip()

        url = (
            f"https://covers.openlibrary.org/b/isbn/"
            f"{isbn}-L.jpg"
        )

        resposta = requests.get(url, timeout=30)

        if resposta.status_code == 200:
            return url

    except Exception as erro:
        print("ERRO:", erro)

    return None

#=========================================================#