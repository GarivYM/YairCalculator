import exceptions


def calc_term(stack: list[int | float], operator: str):
    # BINARY
    if operator == '+':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand + right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '-':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand - right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '*':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(left_operand * right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '/':
        right_operand = stack.pop()
        left_operand = stack.pop()
        if right_operand == 0:
            raise ZeroDivisionError("חלוקה ב-0")
        answer = round(left_operand / right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '^':
        right_operand = stack.pop()
        left_operand = stack.pop()
        approximated_digit_count = (len(str(abs(int(left_operand)))) - 1) * right_operand + 1
        if abs(left_operand) > 1 and right_operand > 0:
            if approximated_digit_count > 3800:
                raise exceptions.ToBigError("המספר גדול מידי")

        if left_operand == 0 and right_operand == 0:
            raise exceptions.UndefinedExpressionError("0^0 אינו מוגדר")
        if left_operand == 0 and right_operand < 0:
            raise ZeroDivisionError("לעלות אפס במספר שלילי זה כמו חלוקה ב-0")
        if left_operand < 0 and right_operand % 1 != 0:
            raise exceptions.UndefinedExpressionError("מספר שלילי לא ניתן לעלות בחזקה לא שלמה")
        answer = round(left_operand ** right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '%':
        right_operand = stack.pop()
        left_operand = stack.pop()
        if right_operand == 0:
            raise ZeroDivisionError("מודולו של אפס")
        answer = round(left_operand % right_operand, 10)
        stack.append(answer)
        return answer

    elif operator == '$':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(max(left_operand, right_operand), 10)
        stack.append(answer)
        return answer

    elif operator == '&':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round(min(left_operand, right_operand), 10)
        stack.append(answer)
        return answer

    elif operator == '@':
        right_operand = stack.pop()
        left_operand = stack.pop()
        answer = round((left_operand + right_operand) / 2, 10)
        stack.append(answer)
        return answer

    # UNARY
    elif operator == '!':

        answer = 1
        operand = stack.pop()
        if operand > 1000:
            raise exceptions.ToBigError("התוצאה גדולה מדי לחישוב.")
        if operand < 0:
            raise exceptions.NegativeFactorialError("עצרת על מספר שלילי")
        elif operand % 1 != 0:
            raise exceptions.DecimalFactorialError("לא ניתן לעשות עצרת למספר לא שלם")
        while operand != 1:
            answer *= operand
            operand -= 1
        answer = round(answer, 10)
        stack.append(answer)
        return answer

    elif operator == '#':
        answer = 0
        operand = stack.pop()
        if operand < 0:
            raise exceptions.CountDigitNegativeError("לא ניתן השתמש באופרטור # על מספר שלילי")
        operand = int(str(operand).replace('.', ''))
        while operand != 0:
            answer += operand % 10
            operand //= 10
        answer = round(answer, 10)
        stack.append(answer)
        return answer

    elif operator == 'u-' or operator == 's-' or operator == '~':
        operand = stack.pop()
        answer = round(operand * -1, 10)
        stack.append(answer)
        return answer
    else:
        return "unknown operator"
