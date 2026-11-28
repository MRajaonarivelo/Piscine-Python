class calculator:

    def __init__(self, vec):
        self._vec = vec

    def __add__(self, object) -> None:
        '''+ operator, prints result'''
        res = [v + object for v in self._vec]
        self._vec = res
        print(res)

    def __mul__(self, object) -> None:
        '''* operator, prints result'''
        res = [v * object for v in self._vec]
        self._vec = res
        print(res)

    def __sub__(self, object) -> None:
        '''- operator, prints result'''
        res = [v - object for v in self._vec]
        self._vec = res
        print(res)

    def __truediv__(self, object) -> None:
        ''' / operator, prints result'''
        try:
            res = [v / object for v in self._vec]
            self._vec = res
            print(res)
        except ZeroDivisionError:
            print("Error: 0 division")
