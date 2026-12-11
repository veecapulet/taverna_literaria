from django import forms
from .models import Livro

class ImportarDadosForm(forms.Form):
    arquivo = forms.FileField()

class LivroForm(forms.ModelForm):

    class Meta:
        model = Livro
        fields = [
        'codigo',
        'titulo',
        'autor',
        'categoria',
        'isbn',
        'quantidade_total',]

    def clean_codigo(self):
        codigo = self.cleaned_data['codigo']

        existe = Livro.objects.filter(
            codigo__iexact=codigo
        )

        if self.instance.pk:
            existe = existe.exclude(pk=self.instance.pk)

        if existe.exists():
            raise forms.ValidationError(
                'Este código já está sendo utilizado.'
            )

        return codigo

    def clean(self):
        cleaned_data = super().clean()

        titulo = cleaned_data.get('titulo')
        autor = cleaned_data.get('autor')
        total = cleaned_data.get('quantidade_total')
        disponivel = cleaned_data.get('quantidade_disponivel')

        # livro duplicado
        if titulo and autor:
            existe = Livro.objects.filter(
                titulo__iexact=titulo,
                autor__iexact=autor
            )

            if self.instance.pk:
                existe = existe.exclude(pk=self.instance.pk)

            if existe.exists():
                raise forms.ValidationError(
                    'Este livro já existe. Vá para Catálogo → Editar.'
                )

        # disponibilidade maior que total
        if (
            total is not None and
            disponivel is not None and
            disponivel > total
        ):
            raise forms.ValidationError(
                'A quantidade disponível não pode ser maior que a quantidade total.'
            )

        return cleaned_data

    def save(self, commit=True):
        livro = super().save(commit=False)

        if not livro.pk:
            livro.quantidade_disponivel = livro.quantidade_total

        if commit:
            livro.save()

        return livro