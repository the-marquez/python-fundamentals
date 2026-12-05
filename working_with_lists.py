
products: list[str] = [''] * 5 # 5 elemts

products[0] = 'Kingston Pendrive 128GB'
products[1] = 'Samsung Galaxy'
products[2] = 'Apple iPhone 15 Pro Max'
products[3] = 'Macbook Air M2'
products[4] = 'Laptop HP ProBook 450 G8'

for i in products:
    for j in range( len(i) ):
        print(end='*')
    print('')
print('')

# products.sort(reverse=True) 

# for index, product in enumerate(products):
#     print(f'Index: {index} | Product: {product}')
    
# products.reverse()

# for index, product in enumerate(products):
#     print(f'Index: {index} | Product: {product}')

# numbers: list[int] = [1, 2, 3, 4, 5, 7]

# numbers.append(10)
# numbers[0] = 100

# numbers.insert(2, 50)

# print(f'Numbers: {numbers}')
# print(f'Numbers (length): {len(numbers)}')
# print(f'Numbers (sum): {sum(numbers)}')
# print(f'Numbers (max): {max(numbers)}')
# print(f'Numbers (min): {min(numbers)}')
# print(f'Numbers (average): {sum(numbers) / len(numbers)}')

# print(f'Number at index 0: {numbers[0]}')
# print(f'Number at index 2: {numbers[2]}')
# print(f'Number at index 4: {numbers[4]}')

# numbers.append('hello world')  # type: ignore

# memory_id: int = id(numbers)

# print(f'Numbers (memory id): {memory_id}')

# for i,e in enumerate( numbers ):
#     print(f'Index: {i} | Element: {e}')