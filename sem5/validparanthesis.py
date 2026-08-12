def isValid(s: str) -> bool:
    # Map closing brackets to their matching opening brackets
    bracket_map = {")": "(", "}": "{", "]": "["}
    stack = []

    for char in s:
        # If it is a closing bracket
        if char in bracket_map:
            # Pop the top element if stack is not empty; else use a dummy value
            top_element = stack.pop() if stack else '#'
            
            # Check if the mapping matches the popped element
            if bracket_map[char] != top_element:
                return False
        else:
            # It is an opening bracket, push to stack
            stack.append(char)

    # If the stack is empty, all brackets matched perfectly
    return not stack

# Input Format handling
if __name__ == "__main__":
    import sys
    input_string = sys.stdin.read().strip()
    
    # Print true or false based on the result
    if isValid(input_string):
        print("true")
    else:
        print("false")