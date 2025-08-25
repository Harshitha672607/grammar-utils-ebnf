from lark import Lark, Transformer

def generate_parse_tree(grammar: str, word: str):
    """
    Generate and return the parse tree.
    """
    parser = Lark(grammar, start="start", parser="lalr")
    return parser.parse(word)

def generate_parse_tree_json(grammar: str, word: str):
    """
    Generate parse tree in JSON format.
    """
    tree = generate_parse_tree(grammar, word)
    return tree.pretty()

def generate_optimized_tree(grammar: str, word: str):
    """
    Generate optimized parse tree.
    """
    parser = Lark(grammar, start="start", parser="lalr", transformer=None)
    return parser.parse(word)
