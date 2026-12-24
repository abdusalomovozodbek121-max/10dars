amal = {
lambda x, y: x + y,
lambda x, y: x - y,
lambda x, y: x * y,
lambda x,y: x / y
}
x = int(input("1-son: "))
amall = input("qays amalni bajaramiz: ")
y = int(input("2-son: "))
if amall == "/" and y == 0:
   print("xatolik yuz berd")
else:
   print(amall[amal](x, y))