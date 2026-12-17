import exceptions
from main import get_priority
UNARY = 0
BINARY = 1
PLACEMENT = 1
PRIORITY = 0
def catch_tilda(expression : str):
    was_tilda = False
    for character in expression:
        if character == "~" and was_tilda:
            raise exceptions.TildaError("לא ניתן שאחרי טילדה תגיע אחת נוספת.")
        if character == "~" and not was_tilda:
            was_tilda = True
        if character.isdigit():
            was_tilda = False

def catch_unfamiliar_character(expression : str,operators : tuple[dict[str,tuple[int,str]],dict[str,int]]):
    for character in expression:
        if not character.isdigit() and get_priority(operators,character) == -1 and character != ".":
            raise exceptions.UnFamiliarError("סימן לא חוקי")


def catch_invalid_unary(expression : str,operators : tuple[dict[str,tuple[int,str]],dict[str,int]]):
    for i in range(len(expression)):
        if expression[i] not in operators[UNARY] and expression[i] in operators[BINARY]:
            if i == 0 or expression[i-1] == '(':
                raise exceptions.NotUnaryError(f"אין אופרטור {expression[i]} אונרי.")
        if expression[i] not in operators[UNARY] and expression[i] in operators[BINARY] and i != len(expression) - 1:
            if expression[i+1] not in operators[UNARY] and expression[i+1] in operators[BINARY]:
                raise exceptions.NotUnaryError(f"{expression[i]} חייב להיות בין שני אופרנדים; ה-{expression[i]} השני פסול.")
