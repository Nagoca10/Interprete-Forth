antlr:
	antlr4 -Dlanguage=Python3 -no-listener -visitor forth.g4
test:
	python3 -m doctest test.txt
clean:
	rm *.interp *.tokens forthLexer.py forthParser.py forthVisitor.py
