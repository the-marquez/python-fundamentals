
def bubble_sort(arr: list | None)->list:
    if arr is None:
        raise ValueError('The list is empty')
    
    total_elements:int = len(arr)
    
    iterations:int = 0
    
    for i in range(total_elements):
        for j in range(total_elements):
            if arr[i] < arr[j]:
                tmp = arr[i]
                arr[i] = arr[j]
                arr[j] = tmp
                iterations += 1
                
    print(f'Total iterations: {iterations}')
    
    return arr


def bubble_sort_optimized(arr: list | None)->list:
    if arr is None:
        raise ValueError('The list is empty')
    
    total_elements:int = len(arr)
    
    iterations:int = 0
    
    for i in range(total_elements):
        swapped: bool = False
        for j in range(total_elements - 1 - i): #Evitamos desbordar el índice j + 1
            if arr[j] > arr[j + 1]:
                tmp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = tmp
                iterations += 1
                swapped = True
                
        if not swapped:
            break
        
    print(f'Total iterations: {iterations}')
    
    return arr


def start_app():
    
    products: list[str] = [''] * 5 # 5 elemts
    products[0] = 'Kingston Pendrive 128GB'
    products[1] = 'Samsung Galaxy'
    products[2] = 'Apple iPhone 15 Pro Max'
    products[3] = 'Macbook Air M2'
    products[4] = 'Laptop HP ProBook 450 G8'
    
    numbers: list[int] = [5, 2, 9, 1, 5, 6, 100, 2300, -1]
    
    print(f'Original Numbers: {numbers}')
    
    print(f'Sorted Numbers: {bubble_sort(numbers)}')
    
    numbers: list[int] = [5, 2, 9, 1, 5, 6, 100, 2300, -1]
    
    print(f'Sorted Numbers (optimized): {bubble_sort_optimized(numbers)}')
    

if __name__ == "__main__":
    
    start_app()
    
