#1.1-misol
numbers = [10, 20, 30, 40, 50]
print(f"Ro'yxat: {numbers}")

if 30 in numbers:
    print("Ro'yxatda 30 bor!")
else:
    print("Ro'yxatda 30 yo'q")

new_roy = numbers[-2:]
print(f"Oxirgi ikki elem: {new_roy}")


#1.2-misol
fruits = ["apple", "banana", "cherry"]
print(f"Ro'yxat: {fruits}")

fruits.append("kiwi")
print(fruits)

fruits.remove("banana")
print(f"Banan o'chirildi: {fruits}")

index = fruits.index("cherry")
fruits.insert(index, 'peach')
print(fruits)

fruits.sort()
print(f"Roy tartiblandi: {fruits}")
