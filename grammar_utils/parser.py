from lark import Lark

def create_parser(grammar: str) -> Lark:
    """
    Create a Lark parser from the given grammar.
    
    Args:
        grammar (str): EBNF grammar definition.
    
    Returns:
        Lark: A parser object.
    """
    return Lark(grammar, start="start", parser="lalr")
