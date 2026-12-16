# Prime numbers are whole numbers greater than 1 that have only two factors: 1 and the number itself. You can't divide them evenly by any other whole number


# A factor is a whole number that divides into another number evenly, leaving no remainder.
# Factors always come in pairs that multiply together to give the original number.

# We run iterations only up to the square root because every larger factor has a smaller factor as its partner.

def is_prime(n):
    if n <= 1:
        return False

    if n <=3:
        return True
        
    if n % 2 == 0 or n % 3 == 0:
        return False

    # for i  in range(4, (n**0.5) + 1):
    #     if n % i == 0:
    #         return False
    i = 5
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
