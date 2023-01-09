```mermaid
flowchart BT
    Bienvenida[Bienvenida: Tema restringido]-->globales
    subgraph globales[Solo miembros, grupos generales]
    Principal[Principal: Tema restringido, anuncios y comunicaciones globales. ]-->Debate[Debate: Tema semilibre, discusiones de la asamblea]
    end
    globales-->Grupos-concretos
    Grupos-concretos-->Internos
    Grupos-concretos-->Externos
    subgraph Externos[Externos: gente no miembro puede entrar]
    Autodiagnostico
    Laboral
    Apoyo-mutuo
    Juegos[Juegos: Requiere invitación, Tema libre]
    end
    subgraph Internos[Internos: solo miembros y colaboradores]
    Wiki
    Difusion
    Etc
    end
```