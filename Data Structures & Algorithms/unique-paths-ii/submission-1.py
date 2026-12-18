class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        if obstacleGrid[0][0] == 1:
            return 0

        g = []
        for i in range(len(obstacleGrid)):
            g.append([0]*len(obstacleGrid[0]))
        g[0][0] = 1

        for i in range(len(obstacleGrid)):
            for j in range(len(obstacleGrid[0])):
                if i != 0 or j != 0:
                    if obstacleGrid[i][j] == 1:
                        g[i][j] = 0
                    else:
                        up = g[i - 1][j] if (i > 0) else 0
                        left = g[i][j-1] if (j > 0) else 0
                        g[i][j] = up + left

        return g[len(g) - 1][len(g[0]) - 1]
