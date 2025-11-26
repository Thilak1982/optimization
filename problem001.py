# The Campus Social Board in New York budgeted $1,500,000 as the bonuses and 
# merits of 503 university teachers. A Salary Differential Evaluation Board, 
# comprising Campus Social Board members, administrators, supervisors and teachers, 
# determined the three variables that should affect bonuses and merits. If we name 
# these variables as CM1, CM2 and CM3, we obtain: CM1: Teachers’ performance measured 
# by the university evaluation instrument. CM2: General services to the university 
# and its students, including voluntary activities, etc. CM3: Professional development, 
# measured by a formula, which includes teaching merits, research, participation in 
# management tasks, etc. All three variables above are measured on a scale ranging 
# from 1 (low) to 5 (high). The points scored during 1 year determine bonuses and 
# merits for the following year. In 2001, the sum of the points of these variables 
# was: CM1 = 1,625 CM2 = 1,409 CM3 = 1,387 The Evaluation Board recommended, and the 
# Campus Social Board accepted, the following rules: • Rule 1: No teacher should 
# receive more than $5,000 for bonuses and merits in any given year. • 
# Rule 2: One CM1 variable point is worth twice a CM2 variable point; 
# one CM1 variable point is worth twice a CM3 variable point. 
# • Rule 3: The value of one of the CM1, CM2, CM3 variable points should be as high 
# as possible, but subject to the total budget and to these rules. 
#  (a) Formulate a linear programming model that can establish the optimum value 
#  of one of the CM1, CM2, CM3 variable points for the year 2002. 
#  (b) Solve the problem. (c) Explain the meaning of the results obtained:



from gurobipy import Model, GRB

# -------- Data --------
total_budget = 1_500_000
CM1_total = 1625
CM2_total = 1409
CM3_total = 1387

# -------- Create Model --------
m = Model("Bonus_Allocation")

# Decision variables: values of one point
v1 = m.addVar(name="v1")  # CM1 point value
v2 = m.addVar(name="v2")  # CM2 point value
v3 = m.addVar(name="v3")  # CM3 point value

# -------- Constraints --------
# Rule 2: CM1 is twice CM2 and CM3
m.addConstr(v1 == 2 * v2, name="CM1_CM2_ratio")
m.addConstr(v1 == 2 * v3, name="CM1_CM3_ratio")

# Budget constraint
m.addConstr(CM1_total * v1 + CM2_total * v2 + CM3_total * v3 <= total_budget,
            name="Budget")

# Non-negativity (optional in Gurobi, but good practice)
m.addConstr(v1 >= 0)
m.addConstr(v2 >= 0)
m.addConstr(v3 >= 0)

# -------- Objective --------
# Maximize the value of CM1 point
m.setObjective(v1+v2+v3, GRB.MAXIMIZE)

# -------- Solve --------
m.optimize()

# -------- Output Results --------
if m.status == GRB.OPTIMAL:
    print("\nOptimal point values:")
    print(f"v1 (CM1 point) = ${v1.X:.2f}")
    print(f"v2 (CM2 point) = ${v2.X:.2f}")
    print(f"v3 (CM3 point) = ${v3.X:.2f}")

    total_spent = CM1_total*v1.X + CM2_total*v2.X + CM3_total*v3.X
    print(f"Total budget used = ${total_spent:.2f}")
