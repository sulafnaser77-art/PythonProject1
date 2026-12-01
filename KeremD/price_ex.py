def new_price(num):
    index=num.index("$")
    new_num=num[:index]
    int_num=int(new_num)
    int_new_num=int_num+5
    return f"{int_new_num}$"



price_1="28$"
new_price_1=new_price(price_1)
print(new_price_1)
price_2="30$"
new_price_2=new_price(price_2)
print(new_price_2)
price_3="40$"
new_price_3=new_price(price_3)
print(new_price_3)
prices_list = [new_price_1, new_price_2, new_price_3]
print(prices_list)