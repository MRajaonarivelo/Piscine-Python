class calculator:
    '''Calculator for dot, add and sous vectors'''

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        '''Prints the dot product of two vectors of the same size'''
        res = 0
        for i in range(len(V1)):
            res += V1[i] * V2[i]
        print(f"Dot product is: {res}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        '''Prints the Add Vector of two vectors of the same size'''
        res = [float(V1[i] + V2[i]) for i in range(len(V1))]
        print(f"Add Vector is : {res}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        '''Prints the Sous Vector of two vectors of the same size'''
        res = [float(V1[i] - V2[i]) for i in range(len(V1))]
        print(f"Sous Vector is: {res}")
