cart1 = {"Milk", "Bread", "Eggs", "Butter"}

cart2 = {"Bread", "Juice", "Eggs", "Cheese"}

items_both_customers_bought=cart1.intersection(cart2)

print("items both customers bought:",items_both_customers_bought)

items_only_customer1_bought=cart1.difference(cart2)

print("items bought only by Customer 1",items_only_customer1_bought)

items_only_customer2_bought=cart2.difference(cart1)

print("items bought only by Customer 2",items_only_customer2_bought)

items_atleast_one_customer_bought=cart1.union(cart2)

print("items bought by at least one customer",items_atleast_one_customer_bought)
