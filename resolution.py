clauses = [('A', 'B'), ('~A', 'C'), ('~B', '~C')]
def resolve(c1, c2):
    result = set()
    for lit1 in c1:
        for lit2 in c2:
            if lit1 == negate(lit2):
                new_clause = set(c1 + c2)
                new_clause.discard(lit1)
                new_clause.discard(lit2)
                result = result.union(new_clause)
    return list(result)
def negate(lit):
    return lit[1:] if lit.startswith('~') else '~' + lit
print("Resolving (A ∨ B) and (¬A ∨ C):")
print("Result:", resolve(['A', 'B'], ['~A', 'C']))