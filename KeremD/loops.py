# loop example
#בקוד הזה אם התנאי מתקיים אז הוא מדלג על שורת ההדפסה בגלל ה CONTINU ואם התנאי לא מתקיים אז הוא עובר לפקודת ההדפסה וישמי לב שפקודת ההדפסה מחוץ לקוד
for i in range(1,10,1):
    i=i*2
    if i>6:
        continue
    print(i)
    print("hello world")
for j in range(1,10,2):
    print(j)
# while_example
number=0
is_pass=True
cntr=10
while is_pass and cntr>0:
    print(number)
    number+=1
    cntr-=1