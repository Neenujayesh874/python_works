product={"code":345,"title":"pe shirt","color":"blue","size":"m","price":1500,"offer":200}

if "offer" in product:

    product["offer"]+=50

else:

    product["offer"]=100

print(product)