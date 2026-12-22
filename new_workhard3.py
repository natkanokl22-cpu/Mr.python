def Get(text_code):
    result = ""
    for Alphabet in text_code:
        if Alphabet == "A": result += "N"
        elif Alphabet == "B": result += "O"
        elif Alphabet == "C": result += "P"
        elif Alphabet == "D": result += "Q"
        elif Alphabet == "E": result += "R"
        elif Alphabet == "F": result += "S"
        elif Alphabet == "G": result += "T"
        elif Alphabet == "H": result += "U"
        elif Alphabet == "I": result += "V"
        elif Alphabet == "J": result += "W"
        elif Alphabet == "K": result += "X"
        elif Alphabet == "L": result += "Y"
        elif Alphabet == "M": result += "Z"
        elif Alphabet == "N": result += "A"
        elif Alphabet == "O": result += "B"
        elif Alphabet == "P": result += "C"
        elif Alphabet == "Q": result += "D"
        elif Alphabet == "R": result += "E"
        elif Alphabet == "S": result += "F"
        elif Alphabet == "T": result += "G"
        elif Alphabet == "U": result += "H"
        elif Alphabet == "V": result += "I"
        elif Alphabet == "W": result += "J"
        elif Alphabet == "X": result += "K"
        elif Alphabet == "Y": result += "L"
        elif Alphabet == "Z": result += "M"
        else:
            result += Alphabet
    return result
print(Get("A"))
print(Get("B"))
print(Get("TECHIT NIMNOUL"))