from scipy.optimize import linprog

obj = [4, -1, 1]

lhs_ineq = [[2, 3, -3]]
rhs_ineq = [1]

lhs_eq = [
    [-4, 1, -2],
    [5, 2, 4]
]
rhs_eq = [-3, 2]

bnd = (None, None) 

opt = linprog(c=obj, A_ub=lhs_ineq, b_ub=rhs_ineq, A_eq=lhs_eq, b_eq=rhs_eq, bounds=bnd, method="highs")

print("Status:", opt.status)
print("Message:", opt.message)
print("X (решение):", opt.x)