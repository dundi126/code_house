numbers = [10,20,30,40,50]

print(numbers[0])
print(numbers[1:3])
print(numbers[-1])
print(numbers[-2])
print(numbers[::-1])

print([0]*10)

numbers[1] = 25

print(numbers)

numbers.append(60)
print(numbers)

numbers.extend([70,80,90])
print(numbers)

numbers.insert(2, 35)
print(numbers)

numbers.append([100,110])
print(numbers)



numbers.remove(10)
print(numbers)

if 25 in numbers:
    numbers.remove(25)
print(numbers)

value = numbers.pop()
print(value)
print(numbers)

value = numbers.pop(2)
print(value)
print(numbers)

del numbers[0]
print(numbers)

print(numbers[1:3])
print(numbers[3:])
print(numbers[-3:])
print(numbers[::2])
print(numbers[::-1])


#pagination
offset = 3
limit = 5
print(numbers[offset:offset+limit])

#sort vs sorted
numbers.sort()
print(numbers)

sorted_numbers = sorted(numbers,reverse=True)
print(sorted_numbers)


result = [x for x in numbers if x > 25]
print(result)

print([x*2 for x in numbers])

transactions = [
    {"id": "T1", "amount": 500},
    {"id": "T2", "amount": 200},
    {"id": "T3", "amount": 800}
]

result = [
    (transaction["id"],transaction["amount"])
    for transaction in transactions
    if transaction["amount"] > 300
]
print(result)