class Solution:
    def findPattern(self, board: List[List[int]], pattern: List[str]) -> List[int]:
        mPtn, nPtn = len(pattern), len(pattern[0])
        upLeftCorners = product(range(len(board)- mPtn + 1), 
                                range(len(board[0])- nPtn + 1))

        for row, col in upLeftCorners:

                partMap = [" "] * 10

                for i, j in product(range(mPtn), range(nPtn)):
                    ch, dig = pattern[i][j], board[row + i][col + j]

                    if ch.isdigit():
                        if dig != int(ch): break

                    elif (ch in partMap and dig != partMap.index(ch)) or (partMap[dig] != " " and partMap[dig] != ch): 
                        break
                        
                    else: partMap[dig] = ch

                else: return [row, col]

        return [-1, -1]
