# Diagrama - Entrega 2 - Streaming de Musica

```mermaid
flowchart TD
    A[Usuario] --> B[Tela Inicial]
    B --> C[Buscar Musica]
    B --> D[Playlist]
    C --> E[Tocar Musica]
    D --> E
    E --> F[Player]
