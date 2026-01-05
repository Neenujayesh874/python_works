lst=[1,2,3,4,5]

evens_chk=list(map(lambda n:n%2==0,lst))

is_all_even=all(evens_chk)

#print(is_all_even)


words=["housefull","beautiful","peaceful","harmful","thinkful","powerful"]

ends_with_ful=[w.endswith("ful") for w in words]

all_ends_with_ful=all(ends_with_ful)

#print(all_ends_with_ful)


words_lst=["program","problem","perfect","apple"]

bool_lst=[w.startswith("pro") for w in words_lst]

any_starts_with_pro=any(bool_lst)

print(any_starts_with_pro)

