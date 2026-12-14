# Practising for loops, while loops, break, and continue

print("For loop: numbers from 1 to 9")
for number in range(1, 10):
    print(number)

print("\nFor loop: odd numbers from 1 to 19")
for number in range(1, 20, 2):
    print(number)

print("\nWhile loop: count down")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Finished!")

print("\nBreak and continue")
for number in range(1, 8):
    if number == 3:
        continue
    if number == 6:
        break
    print(number)
