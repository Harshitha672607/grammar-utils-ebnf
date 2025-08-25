from lark import Lark, UnexpectedInput, UnexpectedCharacters

def validate_grammar(grammar: str) -> bool:
    """
    Validate if a given grammar string is a valid EBNF grammar.
    
    Args:
        grammar (str): EBNF grammar definition.
    
    Returns:
        bool: True if valid, False otherwise.
    """
    try:
        Lark(grammar, start="start", parser="lalr")
        return True
    except (UnexpectedInput, UnexpectedCharacters, Exception) as e:
        print(f"Grammar validation failed: {e}")
        return False
