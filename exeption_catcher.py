import exceptions

UNARY = 0
BINARY = 1
PLACEMENT = 1
PRIORITY = 0


def catch_tilda(expression: str):
    was_tilda = False
    for character in expression:
        if character == "~":
            if was_tilda:
                raise exceptions.TildaError("לא ניתן שאחרי טילדה תגיע אחת נוספת.")
            was_tilda = True
        elif was_tilda:
            if character in "1234567890(":
                was_tilda = False
            elif character == "-":
                continue
            else:
                raise exceptions.TildaError("סדר אופרטורים שאינו יוצר ביטוי חוקי.")


def catch_unfamiliar_character(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]]):
    for character in expression:
        if not character.isdigit() and character not in operators[UNARY] and character not in operators[
            BINARY] and character not in ('.', '(', ')', operators[BINARY]):
            raise exceptions.UnFamiliarError(f" סימן לא חוקי - {character}")


def catch_invalid_binary(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]],
                         clear_unary_binary_confusion):
    for i in range(len(expression)):
        if expression[i] in operators[BINARY] and expression[i] not in operators[UNARY]:
            if i == 0 or expression[i - 1] == "(":
                raise exceptions.OperatorsOrderError(
                    f"אופרטור בינארי {expression[i]} חייב לבוא אחרי מספר או ביטוי, לא בתחילת ביטוי או אחרי סוגריים."
                )


def catch_invalid_unary(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]],
                        clear_unary_binary_confusion):
    if expression[0] in operators[UNARY]:
        if operators[UNARY][expression[0]][PLACEMENT] == "right":
            raise exceptions.OperatorsOrderError(f"אופרטור {expression[0]} נמצא רק מימין למספר או ביטוי")
    if expression[-1] in operators[UNARY]:
        if operators[UNARY][expression[-1]][PLACEMENT] == "left":
            raise exceptions.OperatorsOrderError(f"אופרטור {expression[-1]} נמצא רק משמאל למספר או ביטוי")
    elif expression[-1] in operators[BINARY]:
        raise exceptions.NotUnaryError(f"{expression[-1]} חייב להיות בין שני אופרנדים")
    for i in range(len(expression)):
        if expression[i] not in operators[UNARY] and expression[i] in operators[BINARY]:
            if i == 0 or expression[i - 1] == '(':
                raise exceptions.NotUnaryError(f"אין אופרטור {expression[i]} אונרי.")
            if i != len(expression) - 1:
                if expression[i + 1] not in operators[UNARY] and expression[i + 1] in operators[BINARY]:
                    raise exceptions.NotUnaryError(f"{expression[i]} חייב להיות בין שני אופרנדים")
                elif expression[i - 1] in operators[UNARY] and expression[i - 1] in operators[BINARY]:
                    raise exceptions.NotUnaryError(f"אי אפשר להציב {expression[i]}  אחרי {expression[i - 1]}.")
        elif expression[i] in operators[UNARY] and operators[UNARY][expression[i]][PLACEMENT] == "right":
            if i == 0 or expression[i - 1] == "(":
                raise exceptions.OperatorsOrderError(f"אופרטור {expression[i]} נמצא רק מימין למספר או ביטוי")

    expression = clear_unary_binary_confusion(expression, operators)
    for i in range(len(expression)):
        if i > 0:

            if expression[i] in operators[BINARY] and expression[i - 1] in operators[UNARY]:
                if operators[UNARY][expression[i - 1]][PLACEMENT] == "left":
                    raise exceptions.OperatorsOrderError("סדר אופרטורים שאינו יוצר ביטוי חוקי.")

            if expression[i] in operators[UNARY] and expression[i - 1] in operators[BINARY]:
                if operators[UNARY][expression[i]][PLACEMENT] == "right":
                    raise exceptions.OperatorsOrderError("סדר אופרטורים שאינו יוצר ביטוי חוקי.")

        if expression[i] == '-u':
            if i < len(expression) - 1:
                if expression[i + 1][0] not in ('(', 'u', '0123456789'):
                    raise exceptions.NotValidUnaryError(f"אחרי מינוס אונרי מותר רק מספר, סוגריים או מינוס אונרי נוסף.")


def catch_decimal_point(expression: str):
    was_decimal_point = False
    if expression[0] == '.':
        raise exceptions.DecimalPointError("לא ניתן להתחיל ביטוי עם נקודה דצימלית")
    if expression[-1] == '.':
        raise exceptions.DecimalPointError("לא ניתן לסיים ביטוי עם נקודה דצימלית")
    for i in range(len(expression)):
        if expression[i] == '.':
            if was_decimal_point:
                raise exceptions.DecimalPointError("נקודה דצימלית במקום שגוי")
            else:
                if not expression[i - 1].isdigit() or not expression[i + 1].isdigit():
                    raise exceptions.DecimalPointError("נקודה דצימלית במקום שגוי")
                was_decimal_point = True
        if expression[i].isdigit():
            was_decimal_point = False


def catch_parentheses(expression: str):
    open_count = 0
    for i in range(len(expression)):

        if expression[i] in ('[', ']', '{', '}'):
            raise exceptions.UnFamiliarParenthesesError("מותר להשתמש רק בסוגריים עגולים")
        if expression[i] == '(':
            open_count += 1
        elif expression[i] == ')':
            if i > 0 and expression[i - 1] == '(':
                raise exceptions.EmptyParenthesesError("ביטוי ריק בסוגריים.")
            open_count -= 1
            if open_count < 0:
                raise exceptions.LonelyParenthesesError("סוגריים סוגרים ללא סוגריים פותחים.")
    if open_count != 0:
        raise exceptions.LonelyParenthesesError("חסרים סוגריים סוגרים.")


def catch_invalid_space(expression: str):
    for i in range(len(expression)):
        if i >= 2:
            if expression[i].isdigit() and expression[i - 1].isspace() and expression[i - 2].isdigit():
                raise exceptions.SpaceError("לא ניתן להפריד שני מספרים ברווח")


def catch_errors(expression: str, operators: tuple[dict[str, tuple[int, str]], dict[str, int]],
                 clear_unary_binary_confusion):
    catch_invalid_space(expression)
    catch_decimal_point(expression)
    expression = "".join(expression.split())
    catch_parentheses(expression)
    catch_unfamiliar_character(expression, operators)
    catch_tilda(expression)
    catch_invalid_binary(expression, operators, clear_unary_binary_confusion)
    catch_invalid_unary(expression, operators, clear_unary_binary_confusion)
