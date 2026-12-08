
# Forward Chaining using First Order Logic

# Knowledge Base - Rules
rules = [
    (["Fever(x)", "Cough(x)"], "Flu(x)"),
    (["Infection(x)"], "Fever(x)"),
    (["SoreThroat(x)"], "Cough(x)")
]

# Initial Facts
facts = [
    "Infection(Ravi)",
    "SoreThroat(Ravi)"
]

# Query
query = "Flu(Ravi)"


def forward_chaining(rules, facts, query):

    print("Initial Facts:")
    for fact in facts:
        print(fact)

    print("\nForward Chaining Process:")

    new_fact_added = True

    while new_fact_added:

        new_fact_added = False

        for conditions, conclusion in rules:

            # Replace variable x with Ravi
            instantiated_conditions = [
                c.replace("(x)", "(Ravi)")
                for c in conditions
            ]

            instantiated_conclusion = conclusion.replace(
                "(x)", "(Ravi)"
            )

            # Check whether all conditions are satisfied
            if all(c in facts for c in instantiated_conditions):

                if instantiated_conclusion not in facts:

                    facts.append(instantiated_conclusion)

                    print(
                        instantiated_conditions,
                        "->",
                        instantiated_conclusion
                    )

                    new_fact_added = True

    print("\nFinal Knowledge Base:")
    for fact in facts:
        print(fact)

    # Check query
    if query in facts:
        print("\nQuery:", query)
        print("SUCCESS: Query is proved using Forward Chaining.")
        return True

    else:
        print("\nQuery:", query)
        print("Query cannot be proved.")
        return False


forward_chaining(rules, facts, query)
