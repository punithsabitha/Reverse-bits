n = int(input("Enter your original number: "))

# Convert number to binary 
b = bin(n)[2:]

# Reverse the binary string
rev_b = b[::-1]

# Convert reversed binary back to decimal
rev_n = int(rev_b, 2)

print("Reversed Number:", rev_n)
