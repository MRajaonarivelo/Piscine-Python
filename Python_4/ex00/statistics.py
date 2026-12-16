def mean(*args):
    '''returns the mean of the data passed as args'''
    total = 0
    for x in args:
        total += x
    return total / len(args)


def median(*args):
    '''returns the median of the data passed as args'''
    nums = sorted(args)
    n = len(nums)
    if n % 2:
        return nums[n // 2]
    else:
        return mean(nums[n // 2 - 1], nums[n // 2])


def quartile(*args):
    '''returns the quartiles (Q1 and Q3) of the data passed as args'''
    nums = sorted(args)
    n = len(nums)
    q3 = float(median(*nums[n // 2:]))
    q1 = float(median(*nums[:(n + 1) // 2]))
    return [q1, q3]


def variance(*args):
    '''returns the variance of the data passed as args'''
    m = mean(*args)
    val = [(v - m) ** 2 for v in args]
    return mean(*val)


def standard(*args):
    '''returns the standard deviation of the data passed as args'''
    return variance(*args) ** 0.5


def check(*args):
    '''returns True if args is all int and floats'''
    for i in args:
        if type(i) not in (int, float):
            return False
    return True


def ft_statistics(*args, **kwargs) -> None:
    '''takes an arbitrary amount of numbers (args) and gives
    the statistics requested through keywords (kwargs)'''
    ACTIONS = {"mean": mean, "median": median, "quartile": quartile,
               "std": standard, "var": variance}
    if not len(kwargs.keys()):
        return
    if not check(*args):
        print("ERROR: data must be integers or floats")
        return
    for i in kwargs.values():
        if len(args) == 0:
            print("ERROR: no data")
        elif type(i) is not str:
            print("ERROR: keyword must be a string")
        elif i in ACTIONS:
            print(f"{i} : {ACTIONS[i](*args)}")
