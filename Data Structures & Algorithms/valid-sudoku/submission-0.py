class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Rows
        for row in board:
            if not self.is_valid_unit(row): return False
        
        # Columns  
        for i in range(9):
            col = [board[j][i] for j in range(9)]
            if not self.is_valid_unit(col): return False
        
        # 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                box = [board[box_row*3 + r][box_col*3 + c] 
                      for r in range(3) for c in range(3)]
                if not self.is_valid_unit(box): return False
        
        return True
    
    def is_valid_unit(self, unit):
        check = {}
        for cell in unit:
            if cell != ".":
                if check.get(cell, 0) > 0: return False
                check[cell] = 1
        return True

            

        


        