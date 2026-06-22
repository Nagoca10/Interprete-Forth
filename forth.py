from antlr4 import *
from forthLexer import forthLexer
from forthParser import forthParser
from forthVisitor import forthVisitor
from forth_MyVisitor import MyforthVisitor

def interpret(entrada: str):
    input_stream = InputStream(entrada)

    lexer = forthLexer(input_stream)
    lexer.removeErrorListeners()
    token_stream = CommonTokenStream(lexer)
    parser = forthParser(token_stream)
    parser.removeErrorListeners()
    tree = parser.root()
    #print(tree.toStringTree(recog=parser))
    if parser.getNumberOfSyntaxErrors() == 0:
        visitor = MyforthVisitor()
        try:
            visitor.visit(tree)
        except ZeroDivisionError:
            print("Error: No es pot dividir entre zero")
        except IndexError:
            print("Error: Pila buida")
        except Exception as e:
            print(f"Error inesperat a l'execusió: {e}")
    else:
        print(parser.getNumberOfSyntaxErrors(), 'errors de sintaxi.')
        print(tree.toStringTree(recog=parser))
