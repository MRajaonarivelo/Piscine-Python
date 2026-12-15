def mean(*args) -> float:
    total = 0
    for x in args:
        total += x
    return total / len(args)


def median(*args):
    nums = sorted(args)
    n = len(nums)
    if n % 2:
        return (nums[int(n / 2)])
    else:
        return (int(mean(*[nums[int(n / 2 - 1)], nums[int(n / 2)]])))


def quartile(*args):
    nums = sorted(args)
    n = int(len(nums) / 2)
    q3 = float(median(*nums[n:]))
    if len(nums) % 2:
        q1 = float(median(*nums[:n + 1]))
    else:
        q1 = float(median(*nums[:n]))
    return [q1, q3]


def stdvar(op, *args):
    m = mean(*args)
    val = [(v - m) ** 2 for v in args]
    if (op == "s"):
        return mean(*val) ** 0.5
    else:
        return mean(*val)


def ft_statistics(*args, **kwargs) -> None:
    if len(kwargs.keys()) == 0:
        exit()
    for i in kwargs.values():
        if len(args) == 0:
            print("ERROR")
        elif len(args) and i == "mean":
            print(f"{i} : {mean(*args)}")
        elif len(args) and i == "median":
            print(f"{i} : {median(*args)}")
        elif len(args) and i == "quartile":
            print(f"{i} : {quartile(*args)}")
        elif len(args) and i == "std":
            print(f"{i} : {stdvar("s", *args)}")
        elif len(args) and i == "var":
            print(f"{i} : {stdvar("v", *args)}")
