# Python program to count Prime and Composite numbers
# Input ends when user enters -1

prime_count = 0
composite_count = 0

while True:
    num = int(input("Enter a number (-1 to stop): "))

    if num == -1:
        break

    if num > 1:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime_count += 1
        else:
            composite_count += 1

print("\nTotal Prime Numbers:", prime_count)
print("Total Composite Numbers:", composite_count)
