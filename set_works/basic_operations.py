A = {1, 2, 3, 4, 5}

B = {4, 5, 6, 7, 8}

common_elements=A.intersection(B)

print("elements common to both sets:",common_elements)

difference_set=A.difference(B)

print("elements present in A but not in B:",difference_set)

symmetric_dfrnc_set=A.symmetric_difference(B)

print("symmetric difference between A and B:",symmetric_dfrnc_set)