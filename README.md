# 🎵 Streaming de Música — API RESTful (Entrega 2)

API RESTful desenvolvida em **Python**, **Django 5.2 LTS** e **Django REST Framework** para gerenciamento de um catálogo de streaming de música com persistência relacional em **MySQL 8.0** (via Docker), relacionamentos `1:N` e `N:N`, filtros avançados, proteção de integridade referencial (`HTTP 409 Conflict`) e métricas agregadas.

Projeto desenvolvido pelo **Grupo 18** no **Programa Trilhas Inova (SECTI / FAPEMA - Maranhão)**.

---

## 🚀 Tecnologias Utilizadas

* **Linguagem:** Python 3.12+
* **Framework Web / API:** Django 5.2 LTS & Django REST Framework (DRF)
* **Filtros e Busca:** `django-filter`
* **Banco de Dados:** MySQL 8.0 (containerizado via Docker Compose)
* **Driver & Ambiente:** `mysqlclient` e `python-dotenv`
* **Ferramentas de Apoio:** Docker, DBeaver, Postman, Git & GitHub

---

## 🗂️ Estrutura do Projeto

```text
trilhas-grupo18-streaming-musica/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── exceptions.py          # Handler customizado para ProtectedError (HTTP 409)
│   ├── settings.py            # Configuração MySQL via .env e DRF
│   ├── urls.py                # Roteamento principal (/api/)
│   └── wsgi.py
├── docs/
│   ├── prints/                # Evidências do DBeaver (MySQL) e testes no Postman
│   ├── ROTEIRO_TESTES.md      # Passo a passo de validação dos endpoints
│   └── postman-collection-entrega2.json
├── musicas/
│   ├── migrations/            # Migrações relacionais aplicadas no MySQL
│   ├── admin.py
│   ├── apps.py
│   ├── models.py              # Models Artista, Album, Musica e Playlist
│   ├── serializers.py         # Validações, campos aninhados e musicas_ids
│   ├── urls.py                # DefaultRouter + rota /api/musicas/resumo/
│   └── views.py               # ViewSets, filtros, ação /reproduzir/ e resumo
├── .env.example               # Modelo de variáveis de ambiente
├── .gitignore
├── docker-compose.yml         # Serviço MySQL 8.0 com healthcheck e volume
├── manage.py
├── README.md
└── requirements.txt
```

---

## 🗄️ Modelagem Relacional e Integridade Referencial

O catálogo foi estruturado em **4 entidades principais** e **1 tabela intermediária** gerada automaticamente pelo relacionamento `N:N`:

```mermaid
erDiagram
    ARTISTA ||--o{ ALBUM : "possui (1:N)"
    ALBUM ||--o{ MUSICA : "contem (1:N)"
    PLAYLIST }o--o{ MUSICA : "agrupa (N:N)"

    ARTISTA {
        int id PK
        string nome UK
        string pais
        text biografia
        boolean ativo
    }

    ALBUM {
        int id PK
        string titulo
        int ano_lancamento
        string gravadora
        string capa_url
        int artista_id FK
    }

    MUSICA {
        int id PK
        string titulo
        string genero
        int duracao_seg
        int reproducoes
        date lancamento
        boolean ativa
        datetime criado_em
        int album_id FK
    }

    PLAYLIST {
        int id PK
        string nome
        text descricao
        boolean publica
        datetime criada_em
    }
```

### Regras de Relacionamento (`on_delete`) e Restrições
* **`Artista` $\rightarrow$ `Album` (`1:N`):** Chave estrangeira `artista` em `Album` com `on_delete=models.PROTECT`. Impede a exclusão de um artista enquanto houver álbuns vinculados, retornando **HTTP 409 Conflict**.
* **`Album` $\rightarrow$ `Musica` (`1:N`):** Chave estrangeira `album` em `Musica` com `on_delete=models.PROTECT`. Impede a exclusão de um álbum enquanto houver músicas vinculadas, retornando **HTTP 409 Conflict**. Além disso, há uma `UniqueConstraint` impedindo dois álbuns com o mesmo título para o mesmo artista.
* **`Playlist` $\leftrightarrow$ `Musica` (`N:N`):** Relacionamento `ManyToManyField` (`musicas_playlist_musicas`). Permite associar múltiplas músicas a várias playlists sem que a exclusão da playlist apague as músicas do catálogo.

---

## ⚙️ Como Executar o Projeto Localmente

### 1. Clonar o repositório e configurar o ambiente virtual
```bash
git clone https://github.com/vinicisb/trilhas-grupo18-streaming-musica.git
cd trilhas-grupo18-streaming-musica

python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Configurar as variáveis de ambiente
Copie o arquivo `.env.example` para `.env` e preencha com as credenciais locais do banco:
```bash
cp .env.example .env
```

### 3. Subir o banco MySQL 8.0 com Docker Compose
```bash
docker compose up -d
```
*(Aguarde alguns segundos até o container `mysql` atingir o status `healthy`.)*

### 4. Aplicar as migrações e iniciar o servidor
```bash
python manage.py migrate
python manage.py runserver
```
A API estará disponível em: `http://127.0.0.1:8000/api/`

---

## 🔌 Endpoints da API

| Recurso | Método | Endpoint | Descrição |
| :--- | :--- | :--- | :--- |
| **Artistas** | `GET`, `POST` | `/api/artistas/` | Lista ou cadastra artistas |
| **Artista (Detalhe)** | `GET`, `PUT`, `PATCH`, `DELETE` | `/api/artistas/{id}/` | Consulta, atualiza ou remove artista (`409` se tiver álbuns) |
| **Álbuns** | `GET`, `POST` | `/api/albuns/` | Lista ou cadastra álbuns vinculados a um artista |
| **Álbum (Detalhe)** | `GET`, `PUT`, `PATCH`, `DELETE` | `/api/albuns/{id}/` | Consulta, atualiza ou remove álbum (`409` se tiver músicas) |
| **Músicas** | `GET`, `POST` | `/api/musicas/` | Lista ou cadastra músicas vinculadas a um álbum |
| **Música (Detalhe)** | `GET`, `PUT`, `PATCH`, `DELETE` | `/api/musicas/{id}/` | Consulta, atualiza ou remove música |
| **Reproduzir Música** | `POST` | `/api/musicas/{id}/reproduzir/` | Incrementa atomicamente o contador de reproduções (`F()`) |
| **Resumo do Catálogo** | `GET` | `/api/musicas/resumo/` | Retorna totais de artistas, álbuns, músicas, playlists e reproduções |
| **Playlists** | `GET`, `POST` | `/api/playlists/` | Lista (com músicas aninhadas) ou cria playlist via `musicas_ids` |
| **Playlist (Detalhe)** | `GET`, `PUT`, `PATCH`, `DELETE` | `/api/playlists/{id}/` | Consulta, atualiza faixas ou remove playlist |

### Exemplos de Filtros, Busca e Ordenação
* Filtrar músicas por artista (ID): `GET /api/musicas/?album__artista=1`
* Filtrar músicas por nome exato do artista: `GET /api/musicas/?artista=Henrique & Juliano`
* Filtrar músicas por álbum ou gênero: `GET /api/musicas/?album=1&genero=Sertanejo`
* Busca textual (título, álbum, artista ou gênero): `GET /api/musicas/?search=Arranhao`
* Ordenação por reproduções ou artista: `GET /api/musicas/?ordering=-reproducoes`

---

## 📦 Exemplos de Requisição e Resposta (JSON)

### Criar Playlist (`POST /api/playlists/`) — `201 Created`
**Requisição:**
```json
{
  "nome": "Sertanejo Raiz & Atual",
  "descricao": "As melhores faixas",
  "publica": true,
  "musicas_ids": [1]
}
```
**Resposta:**
```json
{
  "id": 1,
  "nome": "Sertanejo Raiz & Atual",
  "descricao": "As melhores faixas",
  "publica": true,
  "criada_em": "2026-12-13T00:15:51.910777-03:00",
  "musicas": [
    {
      "id": 1,
      "titulo": "Arranhão",
      "album": 1,
      "album_titulo": "Manifesto Musical",
      "artista_nome": "Henrique & Juliano",
      "genero": "Sertanejo",
      "duracao_seg": 195,
      "reproducoes": 0,
      "lancamento": "2021-07-02",
      "ativa": true,
      "criado_em": "2026-12-13T00:14:49.862513-03:00"
    }
  ],
  "total_musicas": 1
}
```

### Resumo do Catálogo (`GET /api/musicas/resumo/`) — `200 OK`
```json
{
  "total_artistas": 1,
  "total_albuns": 1,
  "total_musicas": 1,
  "total_playlists": 1,
  "total_reproducoes": 1
}
```

### Bloqueio de Exclusão (`DELETE /api/artistas/1/`) — `409 Conflict`
```json
{
  "detail": "Não é possível excluir este registro porque há registros vinculados."
}
```

---

## 📸 Evidências de Banco de Dados e Testes

Todas as evidências visuais e a coleção de requisições estão disponíveis na pasta [`docs/`](./docs/):

* **Tabelas criadas no MySQL 8.0 (DBeaver):** [`docs/prints/dbeaver-tabelas.png`](./docs/prints/dbeaver-tabelas.png)
* **Diagrama ER gerado no DBeaver:** [`docs/prints/dbeaver-diagrama-er.png`](./docs/prints/dbeaver-diagrama-er.png)
* **Criação de Playlist com músicas aninhadas (`201 Created`):** [`docs/prints/postman-playlist.png`](./docs/prints/postman-playlist.png)
* **Resumo geral do catálogo (`200 OK`):** [`docs/prints/postman-resumo.png`](./docs/prints/postman-resumo.png)
* **Filtro relacional de músicas por artista (`200 OK`):** [`docs/prints/postman-filtro-artista.png`](./docs/prints/postman-filtro-artista.png)
* **Validação de unicidade de álbum (`400 Bad Request`):** [`docs/prints/postman-erro-400.png`](./docs/prints/postman-erro-400.png)
* **Proteção referencial `PROTECT` (`409 Conflict`):** [`docs/prints/postman-erro-409.png`](./docs/prints/postman-erro-409.png)
* **Coleção Postman (v2.1):** [`docs/postman-collection-entrega2.json`](./docs/postman-collection-entrega2.json)
* **Roteiro de Testes:** [`docs/ROTEIRO_TESTES.md`](./docs/ROTEIRO_TESTES.md)

---

## 👥 Integrantes — Grupo 18

* **Vinicius Bastos Amaral** — Infraestrutura Docker/MySQL 8.0, configurações de ambiente, endpoints/filtros e integração
* **Lucas** — Modelagem relacional (`Artista`, `Album`, `Musica`, `Playlist`) e migrações MySQL
* **Edson** — Serializers relacionais, validações de entrada e suporte aninhado em Playlists
* **Henrique** — ViewSets CRUD, filtros relacionais e tratamento global de `HTTP 409 Conflict`
* **Luana** — Documentação técnica, diagrama ER, roteiro de testes e evidências (DBeaver & Postman)
