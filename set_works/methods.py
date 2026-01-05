set_a={100,200,300,400}

set_b={10,20,30,300,400,40}

union_set=set_a.union(set_b)

print(union_set)

intersection_set=set_a.intersection(set_b)

print(intersection_set)

difference_set=set_a.difference(set_b)

print(difference_set)


set_c={100,200,300,400}

set_d={300,400}

print(set_c.issuperset(set_d))

print(set_d.issuperset(set_c))


symmetric_dfrnc_set=set_a.symmetric_difference(set_b)

print(symmetric_dfrnc_set)


food_items={"tea","coffee","dosa"}

food_items.add("friedrice")

print(food_items)

food_items.remove("dosa")

print(food_items)