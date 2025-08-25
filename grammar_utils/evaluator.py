from lark import Lark, Transformer

class EvalTransformer(Transformer):
    def number(self, items):
        return int(items[0])

    def add(self, items):
        return items[0] + items[1]

    def sub(self, items):
        return items[0] - items[1]

    def mul(self, items):
        return items[0] * items[1]

    def div(self, items):
        return items[0] / items[1]

    def parens(self, items):
        return items[0]

    def start(self, items):
        return items[0]

def expression_evaluation(grammar: str, word: str):
    """
    Evaluate an expression based on the given grammar.
    """
    parser = Lark(grammar, start="start", parser="lalr", transformer=EvalTransformer())
    return parser.parse(word)
