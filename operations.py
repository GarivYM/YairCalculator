def calc_term(stack : list[int | float], operator : str):
    #BINARY
    if operator == '+':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand + right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '-':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand - right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '*':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand * right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '/':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand / right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '^':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand ** right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '%':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand % right_operand,10)
        stack.append(answer)
        return answer

    elif operator == '$':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(max(left_operand, right_operand),10)
        stack.append(answer)
        return answer

    elif operator == '&':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(min(left_operand, right_operand),10)
        stack.append(answer)
        return answer

    elif operator == '@':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round((left_operand + right_operand) / 2,10)
        stack.append(answer)
        return answer

    #UNARY
    elif operator == '!':
        answer = 1
        operand = stack.pop()
        while operand != 1:
            answer *= operand
            operand -= 1
        answer = round(answer,10)
        stack.append(answer)
        return answer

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
        answer = round(answer * operand_sign,10)
        stack.append(answer)
        return answer

    elif operator == 'u-' or operator == 's-' or operator == '~':
        operand = stack.pop()
        answer = round(operand * -1,10)
        stack.append(answer)
        return answer
    else:
        return "unknown operator"