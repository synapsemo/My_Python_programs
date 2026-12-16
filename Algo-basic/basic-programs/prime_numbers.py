# A factor is a whole number that divides into another number evenly, leaving no remainder.
# Factors always come in pairs that multiply together to give the original number.


# n = 20
# primes = []
# is_prime = [True] * (n + 1)

# for i in range(2, n + 1):
#     if is_prime[i]:
#         primes.append(i)

#     for p in primes:
#         if i * p > n:
#             break

#         is_prime[i * p] = False

#         if i % p == 0:
#             break

# print(primes)



n = int(input("Enter a number: "))

if n <= 1:
    print("Not Prime")
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")