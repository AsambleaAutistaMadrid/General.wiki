```mermaid
flowchart TB
    Bienvenida[Grupo de bienvenida.\nPresentamos la asamblea y asesoramos a\n la gente para que encuentre lo que necesita]
    Bienvenida-->Internos
    Bienvenida-->Externos
    subgraph Externos[Externos: Gente no miembro puede entrar]
    Autodiagnostico[Autodiagnóstico\nCharla y organización de sesiones de apoyo]
    Laboral[Apoyo el la búsqueda de empleo.\nTemas laborales.]
    Apoyo-mutuo[Apoyo y acompañamiento mutuo]
    Juegos[Juegos y quedadas Madrid: Requiere invitación. Tema libre]
    end
    Internos[Internos:\nSolo miembros y colaboradores]
    Internos-->Generales
    Internos-->Concretos
    subgraph Generales[Toda la asamblea]
    General[General: Tema restringido.\nAnuncios y comunicaciones globales. ]
    Debate[Debate: Tema semilibre.\nDiscusiones de la asamblea]
    end
    subgraph Concretos[Comisiones]
    Wiki[Webs/Wiki]
    Difusion/RRSS
    Diseno-grafico[Diseño gráfico]
    Cuidados
    Autodiagnóstico
    click Bienvenida "https://t.me/+ZFzhsaTNQv4yOTA0" "Click para entrar en el grupo de bienvenida."
    click Autodiagnostico "https://t.me/+Dn1zHF63pPAxMmU0" "Click para entrar en el grupo de apoyo al autodiagnóstico."
    click Apoyo-mutuo "https://t.me/+7mYMARvZmkJhZDRk" "Click para entrar en el grupo de apoyo mutuo."
    click Laboral "https://t.me/+TrNj7d1ZXlVlMzdk" "Click para entrar en el grupo de autodiagnóstico."
    end
```