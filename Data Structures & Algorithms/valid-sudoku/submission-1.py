class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # {
        #     (0,0,0): [1] + [2] + [4] + [9] + [8]
        #     (0,3,1)
        #     (0,6,2)
        #     (3,0,1)
        #     (3,3,2)
        #     (3,6,3)
        #     (6,0,2)
        #     (6,3,3)
        #     (6,6,4)
        #     (1,0,0) x
        #     (1,1,0) x
        #     (1,2,0) x
        #     (2,0,0) x
        #     (2,1,0) x
        #     (1,3,1) x
        #     (0,6)
        #     (3,0): [3] + [5]
        # }

        ht = defaultdict(set)

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue

                row_key = ("r", i)
                col_key = ("c", j)
                box_key = ("b", i // 3, j // 3)

                if val in ht[row_key] or val in ht[col_key] or val in ht[box_key]:
                    return False

                ht[row_key].add(val)
                ht[col_key].add(val)
                ht[box_key].add(val)

        return True   