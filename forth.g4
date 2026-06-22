// Gramàtica per expressions senzilles
//EOF 
grammar forth;

root : (func | (expr+))+  EOF        // l'etiqueta ja és root
     ;

exprBooleana: ('<' | '<=' | '>' | '>=' | '=' | '<>')   #opRelacional
          | ('and' | 'or' | 'not' )                  #opBooleana
          ;

expr : ('+' | '-' | '*' | '/' | 'mod')          #opAritmetica
     | exprBooleana                            #exBooleana
     | ('swap' | '2swap' | 'dup' | '2dup' | 'over' | '2over' | 'rot' | 'drop' | '2drop') #opPila
     | '.'                                        #imprimirCim
     | '.s'                                       #imprimir                      
     | NUM                                      #numero
     | ID                                       #identificador
     ;



exprFuncio:'recurse' #recursive
          | exprBooleana 'if' (exprFuncio)* ('else' (exprFuncio)*)? 'endif' #cond
          | expr #expressio
          ;

func : ':' ID (exprFuncio)* ';' ;

NUM : '-'? [0-9]+ ;
ID   : [a-zA-Z0-9]+ ;



COM : '(' .*? ')' -> skip;
WS  : [ \t\n\r]+ -> skip ;
LEXICAL_ERROR : . ;
