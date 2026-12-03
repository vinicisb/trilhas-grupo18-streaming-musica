# 🎵 API de Streaming de Música — Grupo 18

API REST desenvolvida em **Django** e **Django REST Framework** para o Projeto Final da trilha de Back-end (Programa Trilhas Inova — SECTI Maranhão). O sistema organiza um catálogo de músicas, permite buscas e filtros avançados e contabiliza reproduções em tempo real.

---

## 👥 Integrantes do Grupo 18

| Nome Completo | Papel no Projeto | GitHub |
| :--- | :--- | :--- |
| Vinicius Bastos Amaral | Líder, Arquitetura de Rotas & Rota Auxiliar |` @vinicisb `|
| Lucas Silva Costa| Modelagem de Banco de Dados & Django Admin | `@eng-costa` |
| Edson Moreira Lima Junior] | Serializers & Validações de Negócio | `@emoreiralimajunior-ai` |
| Antônimo Henrique Pacheco Costa] | Views, Filtros, Paginação & Ação Extra | `@henriquef10` |
| Luana Beatriz Soares e Soares | QA, Testes & Documentação | ` @luabeatriz234com-bit`|

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.12+**
* **Django**
* **Django REST Framework (DRF)**
* **Django Filter** (`django-filter`)
* **SQLite3** (Banco de dados de desenvolvimento)

---

## 🚀 Como Rodar o Projeto Localmente

Siga os passos abaixo para executar a API na sua máquina:

```bash
# 1. Clone o repositório
git clone [https://github.com/vinicisb/trilhas-grupo18-streaming-musica.git](https://github.com/vinicisb/trilhas-grupo18-streaming-musica.git)
cd trilhas-grupo18-streaming-musica.git

# 2. Crie e ative o ambiente virtual (venv)
python -m venv venv
# No Windows:
.\venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute as migrações do banco de dados
python manage.py migrate

# 5. Inicie o servidor local
python manage.py  
