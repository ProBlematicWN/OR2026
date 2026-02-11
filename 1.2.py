from scipy.optimize import linprog

obj = [4, 1]

lhs_ineq = [
    [-4, -3],
    [1, 2]
]
rhs_ineq = [-6, 4]

lhs_eq = [[3, 1]]
rhs_eq = [3]

bnd = (0, None)

res = linprog(c=obj, A_ub=lhs_ineq, b_ub=rhs_ineq, A_eq=lhs_eq, b_eq=rhs_eq, bounds=bnd, method="highs")

print("Status:", res.status)
print("Message:", res.message)
print("X (решение):", res.x)
print("Z (значение функции):", res.fun)