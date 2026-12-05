
def reverse(elements: list)->list:
    
    if len(elements) == 0:
        raise ValueError('The list is empty')
    
    for n in range( len( elements ) // 2 ):
        
        current_element = elements[n]
        reversed_element = elements[ len(elements) - 1 - n ] 
        
        elements[n] = reversed_element
        elements[ len(elements) - 1 - n ] = current_element
        
    return elements 

if __name__ == '__main__':
    
    numbers: list[int] = [1, 2, 3, 4, 5]
    print(f'Original Numbers: {numbers}')
    reversed_numbers = reverse(numbers)
    print(f'Reversed Numbers: {reversed_numbers}')
  
