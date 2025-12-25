# Basically Project Euler Problem #3 Solved by Imper.
# ------------------------------------------------ #
# Task: What is the largest prime factor of a given number?

n=600851475143
factor=2
largest_prime=0

while n>1:
    if n%factor==0:
        largest_prime=factor
        n//=factor
    else:
        factor+=1

print("Largest prime factor: ", largest_prime)
