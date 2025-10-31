# Concatenate all elements in a list into a single string
def concatenate_list(elements):
    result = ''
    for element in elements:
        result += str(element)
    return result
print(concatenate_list([1, 'a', 3, 'b']))  