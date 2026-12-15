def calc_term(stack : list[int | float], operator : str):
    #BINARY
    if operator == '+':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand + right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '-':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand - right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '*':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand * right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '/':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand / right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '^':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand ** right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '%':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = left_operand % right_operand
        stack.append(answer)
        return round(answer, 10)

    elif operator == '$':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = max(left_operand, right_operand)
        stack.append(answer)
        return round(answer, 10)

    elif operator == '&':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = min(left_operand, right_operand)
        stack.append(answer)
        return round(answer, 10)

    elif operator == '@':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = (left_operand + right_operand) / 2
        stack.append(answer)
        return round(answer, 10)

    #UNARY
    elif operator == '!':
        answer = 1
        operand = stack.pop()
        while operand != 1:
            answer *= operand
            operand -= 1
        stack.append(answer)
        return round(answer, 10)

    elif operator == '#':
        answer = 0
        operand_sign = 1
        operand = stack.pop()
        if operand < 0:
            operand *= -1
            operand_sign = -1
        operand = int(str(operand).replace('.',''))
        while operand != 0:
            answer += operand % 10
            operand //= 10
        answer *= operand_sign
        stack.append(answer)
        return round(answer, 10)

    elif operator == 'u-' or operator == 's-' or operator == '~':
        operand = stack.pop()
        answer = operand * -1
        stack.append(answer)
        return round(answer, 10)
    else:
        return "unknown operator"