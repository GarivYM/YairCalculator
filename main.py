import exceptions
from exeption_catcher import catch_errors
from operations import calc_term

UNARY = 0
BINARY = 1
PLACEMENT = 1
PRIORITY = 0
binary_operators = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 4, '%': 4, '$': 5, '&': 5, '@': 5}
unary_operators = {'-': (3, "left"), 'u-': (3, "left"), '!': (6, "right"), '~': (6, "left"), '#': (6, "right"),
                   's-': (7, "left")}


def clear_unary_binary_confusion(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]]):
    new_expression = []
    for i in range(len(expression)):
        if expression[i] in operators[UNARY] and expression[i] in operators[BINARY]:
            if i == 0 or expression[i - 1] == '(' or (len(new_expression) >= 2 and 'u' in new_expression[-1]):
                new_expression.append(f"u{expression[i]}")
            elif expression[i - 1] in operators[BINARY] or \
                    (expression[i - 1] in operators[UNARY] and operators[UNARY][expression[i - 1]][
                        PLACEMENT] == "left"):
                new_expression.append(f"s{expression[i]}")
            else:
                new_expression.append(expression[i])
        else:
            new_expression.append(expression[i])
    return new_expression


def get_priority(operators: tuple[dict[str, tuple[int, str]], dict[str, int]], operator: str):
    if operator in operators[BINARY]:
        return operators[BINARY][operator]
    elif operator in operators[UNARY]:
        return operators[UNARY][operator][PRIORITY]
    else:
        return -1


def differentiate_numbers_by_comma(expression: str):
    was_number = False
    temp = []
    for character in expression:
        if was_number == False and (character.isdigit() or character == "."):
            was_number = True
            temp.append(character)
        elif was_number == True and (character.isdigit() or character == "."):
            temp.append(character)
        elif was_number == True and not (character.isdigit() or character == "."):
            was_number = False
            temp.append(',')
            temp.append(character)
        elif was_number == False and not (character.isdigit() or character == "."):
            temp.append(character)
    # add the final devisor
    if was_number == True:
        temp.append(',')

    return "".join(temp)


def infix_to_postfix(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]]):
    st = []
    res = []
    is_unary = ''
    for character in expression:

        if character == 'u' or character == 's':
            is_unary = character
            continue

            # 2. next character is the operator after 'u' or 's'
        if is_unary:
            op = f"{is_unary}{character}"  # Recombine into "u-"/"s-"
            is_unary = ''
            if operators[UNARY][character][PLACEMENT] == "left":
                while st and st[-1] != "(" and get_priority(operators, st[-1]) > get_priority(operators, op):
                    res.append(st.pop())
                st.append(op)
            elif operators[UNARY][character][PLACEMENT] == "right":
                while st and st[-1] != "(" and get_priority(operators, st[-1]) >= get_priority(operators, op):
                    res.append(st.pop())
                st.append(op)
            continue

        # If operand, add to result
        if character.isdigit() or character == ".":
            res.append(character)
        # devisor between numbers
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

        # If operator that could only have one interpretation
        else:
            # BINARY
            if character in operators[BINARY]:
                while st and st[-1] != '(' and \
                        (get_priority(operators, st[-1]) >= operators[BINARY][
                            character]):  # switch >= into = only if operator is ^ for accurate power towers
                    res.append(st.pop())
                st.append(character)
            # UNARY
            else:
                if operators[UNARY][character][PLACEMENT] == "left":
                    while st and st[-1] != '(' and (
                            get_priority(operators, st[-1]) > get_priority(operators, character)):
                        res.append(st.pop())
                    st.append(character)

                else:
                    while st and st[-1] != '(' and (
                            get_priority(operators, st[-1]) >= get_priority(operators, character)):
                        res.append(st.pop())
                    st.append(character)
    # Pop remaining operators
    while st:
        res.append(st.pop())

    return ''.join(res)


def calc_expression(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]]):
    catch_errors(expression, operators, clear_unary_binary_confusion)
    expression = "".join(expression.split())  # clean white characters
    expression = differentiate_numbers_by_comma(expression)
    expression = "".join(clear_unary_binary_confusion(expression, operators))
    postfix_expression = infix_to_postfix(expression, operators)
    number = 0
    unary_tag = ''
    stack = []
    decimal_flag = False
    for character in postfix_expression:
        if character.isdigit() and decimal_flag == False:
            number = number * 10 + int(character)
        elif character == ".":
            decimal_flag = True
        elif character.isdigit() and decimal_flag == True:
            number = str(number)
            if "." not in number:
                number += "."
            number = number + character
            number = float(number)
        elif character == ',':
            stack.append(number)
            number = 0
            decimal_flag = False
        elif character == 'u' or character == 's':
            unary_tag = character
            decimal_flag = False
            continue
        else:
            try:
                calc_term(stack, f"{unary_tag}{character}")
                unary_tag = ''
            except OverflowError:
                raise OverflowError("תוצאה גדולה מידי")
    if len(stack) > 1:
        raise exceptions.OperatorsOrderError(f"סדר אופרטורים שאינו יוצר ביטוי חוקי.")
    return stack[0]


if __name__ == '__main__':

    while True:
        expression = input("Enter expression: ")
        if expression.strip() == '':
            continue
        else:
            try:
                ans = calc_expression(expression, (unary_operators, binary_operators))
            except Exception as e:
                print(e)
                continue
            print(ans)
