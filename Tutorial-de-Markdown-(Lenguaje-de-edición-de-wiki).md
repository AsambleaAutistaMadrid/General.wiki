## **Presentación**  
Aqui vamos a aprender los elementos que sirven para editar markdown. \
Para cualquier duda, en la sección de edición hay un simbolo de "?" \
en el que se pueden consultar estos elementos. \
Si embargo los tutoriales están en inglés y eso no es accesible \
Markdown es un lenguaje de texto marcado muy sencillo de editar y \
que no requiere conocimientos de programación. Es muy facil de exportar  
y de convertir a otros formatos puesto que es un estandar. Y por supuesto, \
es super accesible que es lo principal de esto. Y si te sabes como funcionan \
los simbolos de edición no necesitas estar pulsando botones para editarlo.

## **Saltos de linea**
Voy a explicar los principales elementos visualmente.   
Primero, para escribir es sencillo. Como en cualquier block de notas. \
Pero la pregunta principal es: "¿Como se hacen los saltos de linea?". \
Hay dos maneras:  
La primera es dejar **DOS** espacios al final de una linea \  
La segunda es usar una barra invertida al final de la linea separada por Un espacio => **\\**  

## **Organización del texto**
Para organizar el texto por niveles y secciones se usa lo siguiente:
# sección  => \#
## subsección  => \#\#
### subsubsección => \#\#\# 
Se pueden usar tantas almohadillas como se requiera => \#\#\#\#\#\#\# 

Listas no ordenadas: => **\***, **\-** o **\+** para cada elemento:
* Elemento 1 => \*
- Elemento 2 => \-
+ Elemento 3 => \+

Lista numerada: => Numero seguido de un punto (1,, 2., n.)  
1. Elemento 1
2. Elemento 2  
3. Elemento 3  

Y se pueden combinar
- Elemento grande 1
  1. Elemento pequeño 1
  2. Elemento pequeño 2
- Elemento grande 2
  - Elemento no numerado 1
  * Elemento no numerado 2

Para citar texto se usa => **\>**
> Cita  
>> Subcita 2
>>> Sub sub cita 3

## Enlaces a recursos  
Para separar secciones manualmente se usa **\*\*\*** o **\-\-\-**
Ejemplo:
***
Para usar urls y enlazar cosas => \[Link con texto\]\(url de la cosa\)  
[Texto del link local (Interno a la wiki) a la página principal](Home)  
[Texto del link externo a la wiki a un video de youtube](https://www.youtube.com/watch?v=dQw4w9WgXcQ)    
  
Para poner imagenes se usa => **\![Alt text o texto de la imagen\]\(Link de la imagen \)**  
Ejemplo:  
![Texto de la imagen/alt text](https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Markdown-mark.svg/120px-Markdown-mark.svg.png)  

Para poner direcciones de email en github se escribe literal => test@email.com

***

## **Formato de texto**
- Negrita: **Ejemplo 1** __Ejemplo 2__  =>  \*\*Ejemplo 1\*\* o \_\_Ejemplo 2\_\_
- Cursiva: _texto en cursiva_  => \*Ejemplo 1\* o \_Ejemplo 2\_
- Monoespaciado: `Ejemplo 1` => \`Ejemplo 1\`  
- Tachado: ~Ejemplo 1~ => \~Ejemplo 1\~
