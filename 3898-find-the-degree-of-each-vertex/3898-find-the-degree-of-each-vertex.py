class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        deg =[]
        for i in matrix:
            deg.append(sum(i))
        return deg
        