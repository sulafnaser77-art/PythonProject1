

price="128$"
replace_price= price.replace('$','ILS')
print(replace_price)
price1="128$"
price_int=price1.replace('$',' ')
price_int_update=int(price_int)
new_price=price_int_update-8
print(price_int)
print(price_int_update)
print(new_price)

text="The price is 28$ including tax"
index_start=text.index("is")
index_end=text.index("$")
price_text=text[index_start+3:index_end]
price_text1=int(price_text)
price_text2=price_text1+2
print(price_text)
print(price_text2)




