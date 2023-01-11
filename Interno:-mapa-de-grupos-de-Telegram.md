```mermaid
flowchart TB
    Bienvenida[Bienvenida: Tema restringido]-->Internos
    Bienvenida[Bienvenida: Tema restringido]-->Externos
    subgraph Externos[Externos: gente no miembro puede entrar]
    Autodiagnostico
    Laboral
    Apoyo-mutuo
    Juegos[Juegos: Requiere invitación, Tema libre]
    end
    Internos[Internos:\nSolo miembros y colaboradores]
    Internos-->Generales
    Internos-->Concretos
    subgraph Generales[Toda la asamblea]
    General[General: Tema restringido, anuncios y comunicaciones globales. ]
    Debate[Debate: Tema semilibre, discusiones de la asamblea]
    end
    subgraph Concretos[Comisiones]
    Wiki
    Difusion/RRSS
    Diseno-grafico
    Cuidados
    end
```