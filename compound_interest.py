# program to calculate compound interest

p = float(input("Principal: "))
r = float(input("Rate (%): "))
t = float(input("Time (Years): "))

ci = p * (1 + r / 100) ** t - p

print("Compound Interest =", round(ci, 2))