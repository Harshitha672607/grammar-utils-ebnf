from lark import Lark, Transformer

class CodeGenTransformer(Transformer):
    def number(self, items):
        return str(items[0])

    def add(self, items):
        return f"({items[0]} + {items[1]})"

    def sub(self, items):
        return f"({items[0]} - {items[1]})"

    def mul(self, items):
        return f"({items[0]} * {items[1]})"

    def div(self, items):
        return f"({items[0]} / {items[1]})"

    def parens(self, items):
        return f"({items[0]})"

    def start(self, items):
        return items[0]

def generate_code(grammar: str, word: str):
    """
    Generate equivalent code string from the parse tree.
    """
    parser = Lark(grammar, start="start", parser="lalr", transformer=CodeGenTransformer())
    return parser.parse(word)
