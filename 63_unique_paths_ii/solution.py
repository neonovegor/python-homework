from typing import List


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        columns = len(obstacleGrid[0])

        if obstacleGrid[0][0] == 1:
            return 0

        paths = []
        for row in range(rows):
            paths.append([0] * columns)
        paths[0][0] = 1

        for row in range(rows):
            for column in range(columns):
                if obstacleGrid[row][column] == 1:
                    continue
                if row > 0:
                    paths[row][column] += paths[row - 1][column]
                if column > 0:
                    paths[row][column] += paths[row][column - 1]

        return paths[rows - 1][columns - 1]
