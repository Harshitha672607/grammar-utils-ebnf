from lark import Lark, UnexpectedInput

def parse_word(parser: Lark, word: str):
    """
    Parse a word using the given parser.
    
    Args:
        parser (Lark): The grammar parser.
        word (str): Input string to parse.
    
    Returns:
        Tree | str: Parse tree if successful, error message otherwise.
    """
    try:
        tree = parser.parse(word)
        return tree
    except UnexpectedInput:
        return "Word doesn't belong to the grammar"
