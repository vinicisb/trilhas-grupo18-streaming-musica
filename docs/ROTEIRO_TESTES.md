# 🧪 Roteiro de Testes da API — Grupo 18

Este documento define os cenários de verificação manual (Postman/Thunder Client) e automatizados para validar todos os requisitos da API de Streaming de Música.

## 1. Fluxo Principal (CRUD)
- [ ] **POST `/api/musicas/` (201 Created):** Cadastrar música com todos os campos válidos (`titulo`, `artista`, `album`, `genero`, `duracao_seg`, `lancamento`). Confirmar se `reproducoes` inicia em `0` e `ativa` em `true`.
- [ ] **GET `/api/musicas/` (200 OK):** Listar catálogo e validar estrutura de paginação (`count`, `next`, `previous`, `results`).
- [ ] **GET `/api/musicas/{id}/` (200 OK):** Consultar detalhes de uma música específica pelo ID.
- [ ] **PATCH `/api/musicas/{id}/` (200 OK):** Atualizar parcialmente o título ou gênero de uma música.
- [ ] **DELETE `/api/musicas/{id}/` (204 No Content):** Remover uma música e confirmar retorno `404` ao consultar o mesmo ID depois.

## 2. Regras de Negócio e Validações (Erros Esperados)
- [ ] **Título vazio ou apenas espaços (`POST` -> 400 Bad Request):** Enviar `"titulo": "   "` e confirmar mensagem de erro em português.
- [ ] **Duração abaixo do mínimo (`POST` -> 400 Bad Request):** Enviar `"duracao_seg": 5` (menor que 10s) e validar bloqueio.
- [ ] **Duração acima do máximo (`POST` -> 400 Bad Request):** Enviar `"duracao_seg": 4000` (maior que 3600s) e validar bloqueio.
- [ ] **ID inexistente (`GET` -> 404 Not Found):** Acessar `/api/musicas/9999/`.
- [ ] **Método não permitido (`DELETE` na raiz -> 405 Method Not Allowed):** Tentar excluir diretamente em `/api/musicas/`.

## 3. Ação Extra, Filtros e Rota Auxiliar
- [ ] **Ação Extra (`POST /api/musicas/{id}/reproduzir/` -> 200 OK):** Executar 2 vezes seguidas e confirmar incremento de `reproducoes` (`0` -> `1` -> `2`).
- [ ] **Filtros por Query String (`GET` -> 200 OK):** Testar `/api/musicas/?artista=...` e `/api/musicas/?genero=...`.
- [ ] **Busca e Ordenação (`GET` -> 200 OK):** Testar `?search=...` e `?ordering=-reproducoes`.
- [ ] **Rota Auxiliar (`GET /api/musicas/resumo/` -> 200 OK):** Confirmar se `total_musicas` e `total_reproducoes` correspondem aos dados cadastrados.
-
