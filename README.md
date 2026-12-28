# rotasdeverao — site em Django

Site de passeios em João Pessoa/PB (layout inspirado em oxentetourjp.com.br), com arquitetura em camadas.

## Como rodar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_rotas        # categorias, 10 passeios, 4 combos
python manage.py createsuperuser    # acesso ao /admin/
python manage.py runserver
```

Testes: `python manage.py test`

## Painel simplificado

A equipe pode acessar `/painel/` para atualizar passeios e preços, cadastrar pacotes e publicar dicas. O acesso é restrito a usuários da equipe (`is_staff`). Crie o usuário pelo `/admin/` ou use `createsuperuser` no primeiro acesso. Postagens salvas como rascunho não aparecem no site; ao publicar, elas ficam disponíveis em `/dicas/`.

## Arquitetura

```
View  ──►  Service  ──►  Repository  ──►  Model (ORM)
(HTTP)    (regras)      (consultas)       (dados)
```

- **models/** — uma entidade por arquivo.
- **repositories/** — única camada que usa `Model.objects`. Herdam de `apps/core/repositories/base_repository.py`.
- **services/** — regras de negócio (filtros, 404, montagem do link do WhatsApp). Recebem repositórios por injeção (fácil de testar).
- **views/** — finas: leem a requisição, chamam o service e renderizam.
- **admin/** e **forms/** — também um arquivo por entidade.

| App | Entidades | Rotas |
|---|---|---|
| `core` | SiteSettings (singleton editável no admin) | `/`, `/quem-somos/`, `/dicas/`, `/politica-de-privacidade/`, `/termos-de-uso/` |
| `tours` | Category, Tour, Combo, ComboDay | `/passeios/`, `/passeios/<slug>/`, `/experiencias-privativas/`, `/combos/`, `/combos/<slug>/`, `/categorias/<slug>/` |
| `reviews` | Review | `/avaliacoes/` |
| `contact` | ContactMessage, ItineraryRequest | `/contato/`, `/passeios/roteiro-personalizado/` |
| `tides` | TideEntry | `/tabua-da-mare/` |

O `HomeService` (core) agrega os services das outras apps para montar a home.
Os formulários salvam o lead no banco e redirecionam para o WhatsApp com a mensagem pronta.

## Antes de publicar

- **Fotos e logo**: não foram copiadas. Os cards usam um gradiente (`cover_color`) até você subir a imagem no admin.
- **Avaliações**: o seed cria 3 *exemplos* (`is_sample=True`). Troque por avaliações reais.
- **Tábua da maré**: cadastre os dados oficiais da Marinha (Porto de Cabedelo) no admin. Nada é inventado.
- **Dados da empresa**: WhatsApp, e-mail, Instagram, endereço, CNPJ e Cadastur vêm com valores provisórios. Preencha em *Admin → Configurações do site*. O selo Cadastur só aparece se marcado.
- **Preços e roteiros** do seed vieram do site de referência. Ajuste para os seus no painel em `/painel/`.
- Os textos de privacidade e termos são só uma base.
- Produção: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS`, Postgres e `collectstatic`.
- **Fotos enviadas pelo painel**: `collectstatic` não copia uploads. No cPanel/Apache, crie a pasta `media` dentro do document root do domínio (normalmente `public_html/media`) e configure `DJANGO_MEDIA_ROOT` no Setup Python App com o caminho absoluto dessa pasta. O Apache então entrega `/media/...` diretamente; não habilite o servidor de arquivos do Django em produção. Copie os uploads existentes preservando as subpastas, como `tours/` e `posts/`.
