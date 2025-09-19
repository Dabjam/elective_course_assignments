def valid(s):

    stack = []
    skob = {
        '(': ')', 
        '[': ']', 
        '{': '}'
    }
    
    for x in s:

        if x == '(' or x == '[' or x == '{':
            stack.append(x)

        elif x == ')' or x == ']' or x == '}':

            if len(stack) == 0:
                return False
            
            last_open = stack.pop()

            if skob[last_open] != x:
                return False
    
    return len(stack) == 0

print(valid("()"))        
print(valid("()[]{}"))  
print(valid("(]"))        
print(valid("([])"))      
print(valid("([)]"))