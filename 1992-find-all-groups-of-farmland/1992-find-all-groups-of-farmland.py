class Solution(object):
    def findFarmland(self, land):

        m = len(land)
        n = len(land[0])

        result = []

        def dfs(r, c):
            if r >= m or c >= n or land[r][c] == 0:
                return

            land[r][c] = 0

            dfs(r + 1, c)
            dfs(r, c + 1)

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    bottom = i
                    right = j

                    while bottom + 1 < m and land[bottom + 1][j] == 1:
                        bottom += 1

                    while right + 1 < n and land[i][right + 1] == 1:
                        right += 1

                    result.append([i, j, bottom, right])

                    for r in range(i, bottom + 1):
                        for c in range(j, right + 1):
                            land[r][c] = 0

        return result
