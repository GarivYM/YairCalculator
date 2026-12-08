def infixToPostfix(expression : str,operators : dict[str,int]):
    st = []
    res = []
    was_number = False
    temp = []
    for character in expression:
        if was_number == False and character.isdigit():
            was_number = True
            temp.append(',')
            temp.append(character)
        elif was_number == True and character.isdigit():
            temp.append(character)
        elif was_number == True and not character.isdigit():
            was_number = False
            temp.append(',')
            temp.append(character)
        elif was_number == False and not character.isdigit():
            temp.append(character)
    #add the final devisor
    if was_number == True:
        temp.append(',')

    expression = "".join(temp)
    for character in expression:
        # If operand, add to result
        if character.isdigit():
            res.append(character)

        #devisor between numbers
        elif character == ',':
            res.append(character)

        # If '(', push to stack
        elif character == '(':
            st.append('(')

        # If ')', pop until '('
        elif character == ')':
            while st and st[-1] != '(':
                res.append(st.pop())
            st.pop()

        # If operator
        else:
            while st and st[-1] != '(' and \
                (operators[st[-1]] > operators[character] or (operators[st[-1]] == operators[character])):
                res.append(st.pop())
            st.append(character)

    # Pop remaining operators
    while st:
        res.append(st.pop())

    return ''.join(res)

if __name__ == '__main__':
    operators = {'+' : 1 , '-' : 1 , '*' : 2 , '/' : 2}
    print(infixToPostfix("(123+56)*4+53",operators))
    #while True:
    #    print(calculate(input()))


