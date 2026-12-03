# Question 4: Write a program to demonstrate type conversion using int(), float() and str().

int_text = input("Enter an integer as text (e.g., 25): ").strip()
float_text = input("Enter a decimal number as text (e.g., 12.75): ").strip()
number = int(input("Enter a number to convert to string: "))

converted_int = int(int_text)
converted_float = float(float_text)
converted_str = str(number)

print(f"'{int_text}' -> int: {converted_int} (type: {type(converted_int).__name__})")
print(f"'{float_text}' -> float: {converted_float} (type: {type(converted_float).__name__})")
print(f"{number} -> str: '{converted_str}' (type: {type(converted_str).__name__})")
