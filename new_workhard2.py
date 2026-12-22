def Get(text_code):
    result = ""
    for number in text_code:
        if number == "0": result += "5"
        elif number == "1": result += "6"
        elif number == "2": result += "7"
        elif number == "3": result += "8"
        elif number == "4": result += "9"
        elif number == "5": result += "0"
        elif number == "6": result += "1"
        elif number == "7": result += "2"
        elif number == "8": result += "3"
        elif number == "9": result += "4"
    return result
print(Get("01234"))
print(Get("98654"))
print(Get("06284"))