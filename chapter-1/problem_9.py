"""
Write a program
that will ask for a
number of days
and then will
show how many
hours, minutes
and seconds are
in that number of
days
"""

days: int = int(input("Enter the numnber of days: "))
hours: int = days * 24
minutes: int = hours * 60
seconds: int = minutes * 60
print(
    f"{days} days is equal to {hours} hours, {minutes} minutes and {seconds} seconds."
)

# OUTPUT:
# Enter the numnber of days: 3
# 3 days is equal to 72 hours, 4320 minutes and 259200 seconds.
