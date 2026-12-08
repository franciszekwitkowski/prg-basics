def input_string(message):
        string = input(message)
        return string

def input_integer(message):
        integer = input(message)
        return int(integer)

def input_real(message):
        real = input(message)
        return float(real)

def input_boolean(message):
        boolean = input(message)
        if boolean == "y":
                return True
        elif boolean == "n":
                return False
        