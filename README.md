# Custom Print Function

A Python project that provides a custom print function with extra features:

## Features
- `caps` : convert strings to uppercase
- `input_type` : show the type of each value
- `count` : count number of elements printed
- `sep` and `end` : customize separators and end character

## Example Usage

```python
from custom_print import custom_print

# Basic printing
custom_print('Bob', 'James', 10)

# Uppercase strings
custom_print('Bob', 'James', 10, caps=True)

# Show value types
custom_print('Bob', 'James', 10, input_type=True)



# Combination of features
custom_print('Bob', 'James', 10, caps=True, input_type=True, show_index=True, sep=', ')
