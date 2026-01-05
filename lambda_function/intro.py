add_numbers=lambda n1,n2:n1+n2

print(add_numbers(3,7))


square=lambda n:n**2

print(square(5))


odd_even=lambda n:"even" if n%2==0 else "odd"

print(odd_even(23))


is_negative=lambda n:True if n<0 else False

print(is_negative(-8))


is_century_year=lambda year:True if year%100==0 else False

print(is_century_year(2000))