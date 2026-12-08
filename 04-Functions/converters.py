def m_to_cm(n):
    return n*100

def cm_to_m(n):
    return n/100

def cm_to_in(n):
    n/2.54

def cm_to_ft(n):
    n/30.48

def in_to_cm(n):
    n*2.54

def ft_to_cm(n):
    n*30.48

if __name__ == "__main__":
    # only execute when you run this module
    # so you can test the functions in this place
    print(f'2m = {m_to_cm(2)}cm')
    print(f'532cm = {cm_to_m(532)}m')

