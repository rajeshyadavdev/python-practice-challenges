# • Ask the user for a number n and print its multiplication table from 1 to 10, and then print it in reverse from 10 down to 1 using a negative step in range().

# • Example (n = 5): 5 x 1 = 5 ... 5 x 10 = 50, then 5 x 10 = 50 ... 5 x 1 = 5.

number:str = input("Enter your number for table: ").strip()

for n in range(1,11):
    print(f"{number} x {n} = {n*int(number)}") 

print("*"*10) 
   
for n in range(10,0,-1):
    print(f"{number} x {n} = {n*int(number)}") 
  

