import ast

# Construye un conjunto con los terminos del archivo que tiene formato de terminos information → [0, 26, 46]
def set_terms(path_file) -> dict:
    terms : dict = {}
    with open(path_file, 'r') as f:
        for line in f:
            # information → [0, 26, 46]
            line = line.split(' â†’ ')
            terms[line[0]] = ast.literal_eval(line[1])
    return terms

terms: dict = set_terms('./resumen.txt')

def get_max_position(terms: dict) -> int:
    max_position = 0
    for term in terms:
        for pos in terms[term]:
            if pos > max_position:
                max_position = pos
    return max_position

def reconstruct_text(terms: dict) -> str:
    max_position = get_max_position(terms)
    text = [''] * (max_position + 1)
    for term in terms:
        for pos in terms[term]:
            text[pos] = term
    return ' '.join(text) # Se agrega un espacio entre cada palabra para formar el texto completo
text = reconstruct_text(terms)
print(text)