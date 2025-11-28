import sys

if len(sys.argv) < 3:
    print("Input should be base rate period")
    exit(0)

base = float(sys.argv[1])
rate = float(sys.argv[2])
period = int(sys.argv[3])
for i in range(period):
    base = base + (base/100)*rate

print(base)