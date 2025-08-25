from grammar_utils import (
    validate_grammar,
    create_parser,
    parse_word,
    generate_parse_tree,
    generate_parse_tree_json,
    generate_optimized_tree,
    expression_evaluation,
    generate_code
)


def main():
    # Example grammar (Arithmetic grammar)
    grammar = """
    start: expr

    ?expr: expr "+" term   -> add
         | expr "-" term   -> sub
         | term

    ?term: term "*" factor -> mul
         | term "/" factor -> div
         | factor

    ?factor: NUMBER        -> number
           | "(" expr ")"  -> parens

    %import common.NUMBER
    %import common.WS
    %ignore WS
    """

    word = "2 + 3 * (4 - 1)"

    print("\n STEP 1: Validate Grammar")
    if not validate_grammar(grammar):
        print(" Invalid grammar")
        return
    print(" Grammar is valid")

    print("\n STEP 2: Create Parser & Parse Word")
    parser = create_parser(grammar)
    tree = parse_word(parser, word)
    print("Parse Result:", tree.pretty() if hasattr(tree, "pretty") else tree)

    print("\n STEP 3: Generate Parse Tree")
    ptree = generate_parse_tree(grammar, word)
    print(ptree.pretty())

    print("\n STEP 4: Generate Parse Tree JSON (pretty string)")
    print(generate_parse_tree_json(grammar, word))

    print("\n STEP 5: Generate Optimized Parse Tree")
    otree = generate_optimized_tree(grammar, word)
    print(otree.pretty())

    print("\n STEP 6: Evaluate Expression")
    result = expression_evaluation(grammar, word)
    print("Evaluation Result:", result)

    print("\n STEP 7: Generate Equivalent Code")
    code = generate_code(grammar, word)
    print("Generated Code:", code)


if __name__ == "__main__":
    main()













# import argparse
# from grammar_utils import (
#     validate_grammar,
#     create_parser,
#     parse_word,
#     generate_parse_tree,
#     generate_parse_tree_json,
#     generate_optimized_tree,
#     expression_evaluation,
#     generate_code,
# )


# def run_demo(grammar: str, word: str):
#     print("\n STEP 1: Validate Grammar")
#     if not validate_grammar(grammar):
#         print(" Invalid grammar")
#         return
#     print(" Grammar is valid")

#     print("\n STEP 2: Create Parser & Parse Word")
#     parser = create_parser(grammar)
#     tree = parse_word(parser, word)
#     print("Parse Result:", tree.pretty() if hasattr(tree, "pretty") else tree)

#     print("\n STEP 3: Generate Parse Tree")
#     ptree = generate_parse_tree(grammar, word)
#     print(ptree.pretty())

#     print("\n STEP 4: Generate Parse Tree JSON")
#     print(generate_parse_tree_json(grammar, word))

#     print("\n STEP 5: Generate Optimized Parse Tree")
#     otree = generate_optimized_tree(grammar, word)
#     print(otree.pretty())

#     print("\n STEP 6: Evaluate Expression")
#     result = expression_evaluation(grammar, word)
#     print("Evaluation Result:", result)

#     print("\n STEP 7: Generate Equivalent Code")
#     code = generate_code(grammar, word)
#     print("Generated Code:", code)


# def main():
#     parser = argparse.ArgumentParser(
#         description="Grammar Utils CLI - Parse, Validate, Evaluate, and Generate Code from Grammars"
#     )
#     parser.add_argument(
#         "--grammar", type=str, required=True,
#         help="Path to grammar file (EBNF format)"
#     )
#     parser.add_argument(
#         "--input", type=str, required=True,
#         help="The input string to parse"
#     )

#     args = parser.parse_args()

#     # Load grammar from file
#     with open(args.grammar, "r", encoding="utf-8") as f:
#         grammar = f.read()

#     # Run demo pipeline
#     run_demo(grammar, args.input)


# if __name__ == "__main__":
#     main()
