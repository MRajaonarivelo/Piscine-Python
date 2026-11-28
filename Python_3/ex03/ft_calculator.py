class calculator:
    '''Calculator for a Vector and a scalar'''

    def __init__(self, vec):
        '''vector calculator constructor'''
        self._vec = vec

    def do_op(self, res) -> None:
        '''stores new operation vector, prints result'''
        self._vec = res
        print(res)

    def __add__(self, object) -> None:
        '''+ operator, prints result'''
        self.do_op([v + object for v in self._vec])

    def __mul__(self, object) -> None:
        '''* operator, prints result'''
        self.do_op([v * object for v in self._vec])

    def __sub__(self, object) -> None:
        '''- operator, prints result'''
        self.do_op([v - object for v in self._vec])

    def __truediv__(self, object) -> None:
        '''/ operator, prints result'''
        try:
            self.do_op([v / object for v in self._vec])
        except ZeroDivisionError:
            print("Error: 0 division")
