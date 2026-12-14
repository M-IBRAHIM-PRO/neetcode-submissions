class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        print(matrix)
        print(len(matrix))
        print(len(matrix[0]))
        for i in range(len(matrix)):
            row=matrix[i]
            left, right=0, len(row)-1
            while left <= right:
                mid=(left+right)//2
                if target == row[mid]:
                    return True
                elif target > row[mid]:
                    left=mid+1
                else:
                    right=mid-1        
        return False