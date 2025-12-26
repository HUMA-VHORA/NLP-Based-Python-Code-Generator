import re

def generate_code(instruction):
    instruction = instruction.lower()

    
    numbers = list(map(int, re.findall(r'\d+', instruction)))

    
    if "print" in instruction and "numbers" in instruction and len(numbers) == 2:
        start, end = numbers
        return f"""for i in range({start}, {end + 1}):
    print(i)
"""

    
    if "print" in instruction and len(numbers) == 0:
        message = instruction.replace("print", "").strip()
        return f'print("{message}")'

    return "# Unable to generate code for the given instruction"


if __name__ == "__main__":
    user_input = input("Enter instruction: ")
    output_code = generate_code(user_input)

    print("\nGenerated Python Code:\n")
    print(output_code)
