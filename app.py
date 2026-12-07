
from algorithms.bubble import bubble_sort_optimized, bubble_sort
from algorithms.reverse_list import reverse

products: list[str] = [''] * 5 

products[0] = 'Kingston Pendrive 128GB'
products[1] = 'Samsung Galaxy'
products[2] = 'Apple iPhone 15 Pro Max'
products[3] = 'Macbook Air M2'
products[4] = 'Laptop HP ProBook 450 G8'

def main()->None:
    
    print(f'Original Products: {products}')
    print(f'Sorted Products: {bubble_sort_optimized(products)}')
    print(f'Reversed Products: {reverse(products)}')

if __name__ == '__main__':

    main()