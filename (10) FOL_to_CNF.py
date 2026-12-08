
# First Order Logic to CNF Conversion

def show(title, expression):
    print("\n" + title)
    print(expression)


print("FIRST ORDER LOGIC TO CNF CONVERSION")
print("=" * 60)


# STATEMENT 1
# Every employee assigned to a project
# has a manager who supervises that employee.

show("STATEMENT 1 - FOL:",
     "Forall x,p [(Employee(x) AND Project(p) "
     "AND Assigned(x,p)) -> "
     "Exists m (Manager(m) AND Supervises(m,x))]")

show("After removing implication:",
     "Forall x,p [NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR "
     "Exists m (Manager(m) AND Supervises(m,x))]")

show("After Skolemization:",
     "NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) "
     "OR Manager(f(x,p))")

show("FINAL CNF - STATEMENT 1:",
     "(NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR Manager(f(x,p))) "
     "AND "
     "(NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR Supervises(f(x,p),x))")


# STATEMENT 2
# For every project assigned to an employee,
# the manager allocates at least one resource.

show("STATEMENT 2 - FOL:",
     "Forall x,p [(Employee(x) AND Project(p) "
     "AND Assigned(x,p)) -> "
     "Exists m,r (Manager(m) AND Resource(r) "
     "AND Allocates(m,r,p))]")

show("After removing implication:",
     "Forall x,p [NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR "
     "Exists m,r (Manager(m) AND Resource(r) "
     "AND Allocates(m,r,p))]")

show("After Skolemization:",
     "NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) "
     "OR Manager(g(x,p)) "
     "AND Resource(h(x,p)) "
     "AND Allocates(g(x,p),h(x,p),p)")


show("FINAL CNF - STATEMENT 2:",
     "(NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR Manager(g(x,p))) "
     "AND "
     "(NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR Resource(h(x,p))) "
     "AND "
     "(NOT Employee(x) OR NOT Project(p) "
     "OR NOT Assigned(x,p) OR "
     "Allocates(g(x,p),h(x,p),p))")


# STATEMENT 3
# Every student is eligible iff the student
# completed all mandatory courses and has no disciplinary record.

show("STATEMENT 3 - FOL:",
     "Forall s [Student(s) -> "
     "(Eligible(s) <-> "
     "(Forall c (Mandatory(c) -> Completed(s,c)) "
     "AND NOT DisciplinaryRecord(s)))]")


show("After eliminating biconditional and implication:",
     "Forall s [NOT Student(s) OR "
     "(NOT Eligible(s) OR "
     "(Forall c (NOT Mandatory(c) OR Completed(s,c)) "
     "AND NOT DisciplinaryRecord(s))) "
     "AND "
     "(Eligible(s) OR "
     "NOT (Forall c (NOT Mandatory(c) OR Completed(s,c)) "
     "AND NOT DisciplinaryRecord(s)))]")


show("After moving negations inward and Skolemization:",
     "NOT Student(s) OR NOT Eligible(s) "
     "OR NOT Mandatory(c) OR Completed(s,c) "
     "AND "
     "NOT Student(s) OR NOT Eligible(s) "
     "OR NOT DisciplinaryRecord(s) "
     "AND "
     "NOT Student(s) OR Eligible(s) "
     "OR Mandatory(f(s)) "
     "AND "
     "NOT Student(s) OR Eligible(s) "
     "OR NOT Completed(s,f(s)) "
     "AND "
     "NOT Student(s) OR Eligible(s) "
     "OR DisciplinaryRecord(s)")


print("\n" + "=" * 60)
print("CNF CONVERSION COMPLETED")
