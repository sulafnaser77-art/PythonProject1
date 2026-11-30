first_name=input('enter your first name:')
last_name=input('enter your last name:')
first_len=len(first_name)
last_len=len(last_name)
if first_len>last_len:
    print(f"first name:{first_name } is more longer than last name{last_name}")
else:
    print(f"last name:{last_name} is more longer than first name{first_name }")