from typing import Any

def custom_print(*values: object,
    sep: str | None = " ",
    end: str | None = "\n",
    caps: bool = False,
    input_type: bool = False) -> None:



    new_values = []
    for value in values:
        if  isinstance(value, str) and caps:
            new_values.append(value.upper())
           
        else:
            new_values.append(value)

    value_types=[]
    if input_type:
        for value in new_values:
             value_types.append((value,type(value)))
        print(f"Values and their types: {value_types}")
    print(*new_values, sep=sep, end=end)

    count_values = len(values)
    print(f"Number of values printed: {count_values}")
    print("-------------------------------")

