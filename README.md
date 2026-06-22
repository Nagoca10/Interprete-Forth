# Intérprete de Forth
Este proyecto es un pequeño interprete del lenguaje de programación Forth que permite interpretar códigos básicos.

## Introducción
El lenguaje Forth es un lenguaje que trabaja con una pila donde todas las operaciones se ejecutan sobre los valores guardados en esta.

## Requisitos necesarios para ejecutar
Para ejecutar el intérprete es necesario instalar los siguientes programas:
- Python3
- python pip
- python venv
 
Ahora, para realizar la instalación en Linux se usan los siguientes comandos:
```bash
mkdir treball
cd treball
python3 -m venv lp
source lp/bin/activate
pip install antlr4-tools
antlr4
pip install antlr4-python3-runtime==4.13.2
deactivate
```

## Uso
Para usarlo realizamos los siguientes comandos 
```bash
cd treball
source lp/bin/activate
cd practica
```
Una vez en la carpeta de la práctica basta con hacer make antlr para que se creen los archivos necesarios. Ahora, para ejecutar el intérprete escribimos python3 -i forth.py. Con make test se ejecutarán todos los test del fichero test.txt y en caso de querer borrar los documentos que se generan con make antlr se puede ejecutar make clean. Se puede observar el funcionamiento en el siguiente ejemplo:

```bash
make antlr
python3 -i forth.py
>>> interptret(' 2 3 + .') #Para escribir en el interprete
5
>>> quit() #Para salir del interprete
make test #Para ejecutar los tests
```


## Sintaxi 

En este intérprete de Forth la sintaxis básica consiste en un conjunto de funciónes i/o expresiones que no pude ser vacío. 

### funciónes
La sintaxis de la función es la siguiente:
```bash
':' ID (exprFuncio)* ';'
```
Una función siempre comienza con dos puntos y continua con un identificador que es el nombre de la función. Este nombre, en esta práctica, puede ser una combinación de letras mayúsculas, minúsculas y/o números, pero siempre ha de tener al menos una letra. Además no puede coincidir con el nombre de ninguna de funciónes que manipulan la pila explicadas más adelante. 

Lo siguiente que sigue es algún o ningún conjunto de expresiones válidas dentro de una función, que más adelante se verá que una de estas expresiones válidas es una expresión. Para finalizar, toda función se tiene que cerrar con punto y coma.

#### Expresiones válidas de una función

Dentro de una función podemos tener las siguientes expresiones de función:

- recurse: esta palabra permite realizar recursividad dentro de una función.

- condicional: esta expresión sigue la sintaxis siguiente:
```bash
exprBooleana 'if' (exprFuncio)* ('else' (exprFuncio)*)? 'endif'
```

En realidad en Forth no hay un tipo booleano como tal, pero se interpreta que el 0 es false y el -1 true. Delante de un if realmente no tendría por qué haber una condición. Lo que hace Forth en esta situación es mirar el valor de la cima de la pila y ejecutar el else si el valor es 0 o el if si no es cero.

En este caso, la práctica especificaba que la sintaxis del if era con un una condicion delante y por tanto se desarrolló la sintaxis siguiendo esta especificación. Aun así, el if está implementado para funcionar como Forth. Si el valor tomado de la pila es -1 se realizara la parte que va después del if que es algún o ningún conjunto de expresiones de función. En caso de que el valor hubiera sido un 0 entonces en caso de haber 'else' se ejecutaría el conjunto de expresiones de detrás del 'else'. Finalmente, la condicional finaliza con un 'endif'.

- expresiones: están explicadas a continuación.

### Expresiones

#### Operadores aritméticos
Este intérprete solo contempla números enteros, no es posible utilizar otro tipo como double o float. Las operaciones aritméticas que permite son cinco: la suma (+), la resta (-), la multiplicación (*), la división entera (/), y el módulo (mod).

Todas las operaciones cogen los dos elementos de la cima de la pila y en consecuencia desaparecen. El resultado se coloca en la cima.

#### Expresiones booleanas
Estas expresiones son las mencionadas en el caso del 'if' i engloba los siguientes operadores.

##### Operadores relacionales
Este intérprete permite los diferentes operadores relacionales existentes: el menor que (<), el menor o igual que (<=), el mayor que (>), el mayor o igual que (>=), el igual (=), i el diferente (<>).

Todas las operaciones cogen los dos elementos de la cima de la pila y en consecuencia desaparecen. El resultado se coloca en la cima y será un 0, falso, o un -1, cierto.

##### Operadores booleanos
Este intérprete permite los siguientes operadores booleanos: el and (and), el or (or) y el not (not).

Todas las operaciones cogen los dos elementos de la cima de la pila y en consecuencia desaparecen, salvo en el caso de not que solo coge uno. El resultado se coloca en la cima.

En este caso no se especificaba en la práctica como se implementan, por tanto, decidí implementarlo como vi que se hacía en Forth, que es coger los valores de la pila y aplicar el operador bit a bit. Si los valores de la pila eran 0 o -1 el resultado será coherente, en otro caso no lo será. 

#### Imprimir la cima
Con (.) se puede imprimir por pantalla el elemento de la cima de la pila, pero este será eliminado de la pila.

#### Imprimir la pila
Con (.s) se puede imprimir por pantalla toda la pila y ningún elemento de esta será eliminado.

#### Funciones de pila
Forth cuenta con funciones que manipulan la pila y son las siguientes:
- swap: intercambia de orden los dos elementos de la cima de la pila.

```bash
1 2 3 4 5 swap .s
>>> [1, 2, 3, 5, 4]
```
- 2swap: intercambia de orden las dos parejas de elementos de la cima de la pila.

```bash
1 2 3 4 5 2swap .s
>>> [1, 4, 5, 2, 3]
```
- dup: duplica el elemento que está en la cima de la pila.

```bash
1 2 3 4 5 dup .s
>>> [1, 2, 3, 4, 5, 5]
```
- 2dup: duplica la pareja de elementos que está en la cima de la pila.

```bash
1 2 3 4 5 2dup .s
>>> [1, 2, 3, 4, 5, 4, 5]
```
- over: hace un push a la pila del elemento que está por debajo del de la cima de la pila

```bash
1 2 3 4 5 over .s
>>> [1, 2, 3, 4, 5, 4]
``` 
- 2over:hace un push a la pila de la pareja de elementos que está por debajo de la de la cima de la pila

```bash
1 2 3 4 5 2over .s
>>> [1, 2, 3, 4, 5, 2, 3]
``` 
- rot: mueve el segundo elemento desde la cima de la pila a la pila.

```bash
1 2 3 4 5 rot .s
>>> [1, 2, 4, 5, 3]
``` 
- drop: elimina el elemento que está en la cima de la pila.

```bash
1 2 3 4 5 drop .s
>>> [1, 2, 3, 4]
``` 
- 2drop: elimina la pareja de elementos que está en la cima de la pila.

```bash
1 2 3 4 5 2drop .s
>>> [1, 2, 3]
``` 

### Comentarios
Para hacer un comentario en el código de Forth solamente hay que escribirlo entre paréntesis. El intérprete se encarga de no procesar los comentarios.

### Errores
Durante la ejecución se pueden generar diversos errores que se atrapan para que el programa no pete. Solo se tratan los errores de sintaxis, de pila vacía y de división entre 0. Los errores pueden ser:

- Error de sintaxis: En este caso se muestra un mensaje mencionando la cantidad de errores de sintaxis que hay y se escribe el árbol que se genera para ver más visualmente el error.

- Error de división entre 0: Este error puede suceder al dividir un número entre cero y genera un mensaje avisando del error. Además, si se genera el error no se sigue ejecutando el intérprete porque arrastraría el error.

- Error de pila vacía: Este error puede suceder al ejecutar alguna operación que toma valores de la pila y genera un mensaje avisando del error. Además, si se genera el error no se sigue ejecutando el intérprete porque arrastraría el error.

- Otro tipo de error: Cualquier otro tipo de error como llamar a una función no declarada entre otros hace que se genere un mensaje de error. Además, si se genera el error no se sigue ejecutando el intérprete porque arrastraría el error.


