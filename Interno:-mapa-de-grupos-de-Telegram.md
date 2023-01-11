```mermaid
flowchart TB
    Bienvenida[Grupo de bienvenida.\n Presentamos la asamblea y asesoramos a\n la gente para que encuentre lo que necesita]
    Bienvenida-->Internos
    Bienvenida-->Externos
    subgraph Externos[Externos: Gente no miembro puede entrar]
    Autodiagnostico[Autodiagnostico: Charla y organización de sesiones de apoyo]
    Laboral[Apoyo laboral]
    Apoyo-mutuo[Apoyo y acompañamiento mútuo]
    Juegos[Juegos y quedadas Madrid: Requiere invitación. Tema libre]
    end
    Internos[Internos:\nSolo miembros y colaboradores]
    Internos-->Generales
    Internos-->Concretos
    subgraph Generales[Toda la asamblea]
    General[General: Tema restringido, anuncios y comunicaciones globales. ]
    Debate[Debate: Tema semilibre, discusiones de la asamblea]
    end
    subgraph Concretos[Comisiones]
    Wiki[Webs/Wiki]
    Difusion/RRSS
    Diseno-grafico[Diseño gráfico]
    Cuidados
    end
```