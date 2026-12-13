import time
num = "123456789" * 500

count = 0

start = time.time()
for i in range(1, len(num)):
    if int(num[0:i]) % 2 == 0 and int(num[i:len(num)]) % 2 == 0:
        count += 2
    elif int(num[0:i]) % 2 == 1 and int(num[i:len(num)]) % 2 == 0:
        count += 1
    elif int(num[0:i]) % 2 == 0 and int(num[i:len(num)]) % 2 == 1:
        count += 1
    elif int(num[0:i]) % 2 == 1 and int(num[i:len(num)]) % 2 == 1:
        count += 1

print("Time taken:", time.time() - start)
print(count)

count = 0
start = time.time()
last_digit = int(num[-1])

for i in range(1, len(num)):
    left_digit = int(num[i - 1])

    if left_digit % 2 == 0 and last_digit % 2 == 0:
        count += 2
    else:
        count += 1
print("Time taken:", time.time() - start)
print(count)
