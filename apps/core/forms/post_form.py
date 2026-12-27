from django import forms

from apps.core.models import Post

from .slug_helpers import unique_slug


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "summary", "body", "image", "status")
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 2, "placeholder": "Uma frase curta que aparece na lista de dicas"}),
            "body": forms.Textarea(attrs={"rows": 12, "placeholder": "Escreva o texto da sua postagem aqui"}),
        }
        help_texts = {
            "image": "Opcional. Escolha uma foto para ilustrar a postagem.",
            "status": "Rascunhos ficam privados; publicados aparecem na página Dicas.",
        }

    def save(self, commit=True):
        post = super().save(commit=False)
        if not post.slug:
            post.slug = unique_slug(Post, post.title, post.pk)
        if commit:
            post.save()
        return post