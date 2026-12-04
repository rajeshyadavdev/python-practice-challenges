# Ask the user to keep entering numbers one by one until they enter 0 (the sentinel value to stop). Once they enter 0, stop the loop and display:
# 1. Total Count of valid numbers entered (not counting the 0 used to exit)
# 2. Sum of all numbers
# 3. Average of all numbers
# 4. Largest and Smallest numbers entered

largest: int | None = None
smallest: int | None = None
total_sum: int = 0
count: int = 0

while True:
    number: int = int(input("Enter a number (or 0 to stop): "))
    if number == 0:
        break

    if largest is None or smallest is None:
        largest = number
        smallest = number
    else:
        largest = max(largest, number)
        smallest = min(smallest, number)

    total_sum += number
    count += 1

if count == 0:
    print("No numbers entered.")
else:
    average: float = total_sum / count
    print(f"Count: {count}")
    print(f"Sum: {total_sum}")
    print(f"Average: {average:.2f}")
    print(f"Smallest: {smallest} | Largest: {largest}")
