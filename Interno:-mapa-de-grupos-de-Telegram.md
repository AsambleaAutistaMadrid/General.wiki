```mermaid
flowchart BT
    Bienvenida[Bienvenida: Tema restringido]-->globales
    subgraph globales[Solo miembros, grupos generales]
    Principal[Principal: Tema restringido, anuncios y comunicaciones globales. ]-->Debate
    Debate[Debate: Tema semilibre, discusiones de la asamblea]-->Juegos[Juegos: Tema libre]
    end
    globales-->Comisiones
    Comisiones-->Internos
    Comisiones-->Externos
    subgraph Externos[Externos: gente no miembro puede entrar]
    Autodiagnostico
    Laboral
    Apoyo-mutuo
    end
    subgraph Internos[Internos: solo miembros y colaboradores]
    Wiki
    Difusion
    Etc
    end
```