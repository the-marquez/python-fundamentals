
numbers: list[int] = [1, 2, 3, 4, 5, 7]

numbers.append(10)
numbers[0] = 100

numbers.insert(2, 50)

print(f'Numbers: {numbers}')
print(f'Numbers (length): {len(numbers)}')
print(f'Numbers (sum): {sum(numbers)}')
print(f'Numbers (max): {max(numbers)}')
print(f'Numbers (min): {min(numbers)}')
print(f'Numbers (average): {sum(numbers) / len(numbers)}')

print(f'Number at index 0: {numbers[0]}')
print(f'Number at index 2: {numbers[2]}')
print(f'Number at index 4: {numbers[4]}')

numbers.append('hello world')  # type: ignore

memory_id: int = id(numbers)

print(f'Numbers (memory id): {memory_id}')

for i,e in enumerate( numbers ):
    print(f'Index: {i} | Element: {e}')