from antlr4 import *
from forthParser import forthParser
from forthVisitor import forthVisitor
#from myFunctions import myFunctions

class MyforthVisitor(ParseTreeVisitor):

    def __init__(self):
        self.pila = []
        self.dicFun = {}
        self.context = ''

    def visitRoot(self, ctx:forthParser.RootContext):
        self.visitChildren(ctx)

    def visitExBooleana(self, ctx:forthParser.ExBooleanaContext):
        self.visitChildren(ctx)

    def visitOpAritmetica(self, ctx:forthParser.OpAritmeticaContext):
        [operador] = list(ctx.getChildren())
        operand2 = self.pila[-1]
        self.pila.pop()
        operand1 = self.pila[-1]
        self.pila.pop()
        if (operador.getText() == '+'):
            self.pila.append(operand1 + operand2)
        elif (operador.getText() == '-'):
            self.pila.append(operand1 - operand2)
        elif (operador.getText() == '*'):
            self.pila.append(operand1 * operand2)
        elif (operador.getText() == '/'):
            self.pila.append(operand1 // operand2)
        else:
            self.pila.append(operand1 % operand2)

    def visitOpRelacional(self, ctx:forthParser.OpRelacionalContext):
        [operador] = list(ctx.getChildren())
        operand2 = self.pila[-1]
        self.pila.pop()
        operand1 = self.pila[-1]
        self.pila.pop()
        aux = 0
        if (operador.getText() == '<'):
            if (operand1 < operand2):
                aux = -1
        elif (operador.getText() == '<='):
            if (operand1 <= operand2):
                aux = -1
        elif (operador.getText() == '>'):
            if (operand1 > operand2):
                aux = -1
        elif (operador.getText() == '>='):
            if (operand1 >= operand2):
                aux = -1
        elif (operador.getText() == '='):
            if (operand1 == operand2):
                aux = -1
        elif (operador.getText() == '<>'):
            if (operand1 != operand2):
                aux = -1
        self.pila.append(aux)        

    def visitOpBooleana(self, ctx:forthParser.OpBooleanaContext):
        [operador] = list(ctx.getChildren())
        operand2 = self.pila[-1]
        self.pila.pop()
        if (operador.getText() == 'and'):
            operand1 = self.pila[-1]
            self.pila.pop()
            self.pila.append(operand1 & operand2) 
        elif (operador.getText() == 'or'):
            operand1 = self.pila[-1]
            self.pila.pop()
            self.pila.append(operand1 | operand2)
        elif (operador.getText() == 'not'):
            self.pila.append(~operand2)

    def visitOpPila(self, ctx:forthParser.OpPilaContext):
        [operador] = list(ctx.getChildren())
        if (operador.getText() == 'swap'):
            operand1 = self.pila[-1]
            self.pila[-1] = self.pila[-2]
            self.pila[-2] = operand1
        elif (operador.getText() == '2swap'):
            operand1 = self.pila[-1]
            operand2 = self.pila[-2]
            operand3 = self.pila[-3]
            operand4 = self.pila[-4]
            self.pila[-1] = operand3
            self.pila[-2] = operand4
            self.pila[-3] = operand1
            self.pila[-4] = operand2
        elif (operador.getText() == 'dup'):
            self.pila.append(self.pila[-1])
        elif (operador.getText() == '2dup'):
            self.pila.append(self.pila[-2])
            self.pila.append(self.pila[-2])
        elif (operador.getText() == 'over'): 
            self.pila.append(self.pila[-2])
        elif (operador.getText() == '2over'): 
            self.pila.append(self.pila[-4])
            self.pila.append(self.pila[-4])
        elif (operador.getText() == 'rot'):
            operand1 = self.pila[-3]
            self.pila[-3] = self.pila[-2]
            self.pila[-2] = self.pila[-1]
            self.pila[-1] = operand1
        elif (operador.getText() == 'drop'): 
            self.pila.pop()
        elif (operador.getText() == '2drop'): 
            self.pila.pop()
            self.pila.pop()

    def visitImprimirCim(self, ctx:forthParser.ImprimirCimContext):
        cim = self.pila[-1]
        self.pila.pop()
        print(cim)

    def visitImprimir(self, ctx:forthParser.ImprimirContext):
        print(self.pila)

    def visitNumero(self, ctx:forthParser.NumeroContext):
        [numero] = list(ctx.getChildren())
        self.pila.append(int(numero.getText()))

    def visitIdentificador(self, ctx:forthParser.IdentificadorContext):
        [id] = list(ctx.getChildren())
        aux = self.context
        self.context = id.getText()
        l = self.dicFun[id.getText()]
        for i in range(2, len(l)):
            self.visit(l[i])
        self.context = aux

    def visitRecursive(self, ctx:forthParser.RecursiveContext):
        l = self.dicFun[self.context]
        for i in range(2, len(l)):
            self.visit(l[i])

    def visitCond(self, ctx:forthParser.CondContext):
        l = list(ctx.getChildren())
        self.visit(l[0])
        operand1 = self.pila[-1]
        self.pila.pop()
        if (operand1 != 0):
            for i in range(2, len(l)):
                if l[i].getText() == 'else' or l[i].getText == 'endif': 
                    break
                self.visit(l[i]) 
        else:
            aux = 2
            while l[aux].getText() != 'else' and l[aux].getText() != 'endif':
                aux = aux + 1
            for i in range(aux, len(l)):
                if l[i].getText != 'endif':
                    self.visit(l[i])

    def visitExpressio(self, ctx:forthParser.ExpressioContext):
        self.visitChildren(ctx)

    def visitFunc(self, ctx:forthParser.FuncContext):
        l = list(ctx.getChildren())
        self.dicFun[l[1].getText()] = l

 