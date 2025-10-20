def cacti_number(plot: list) -> int:

    rows = len(plot)
    if rows == 0:
        return 0
    cols = len(plot[0])
    
    new_cacti_count = 0
    
    for r in range(rows):
        for c in range(cols):

            if plot[r][c] == 0:

                can_plant = True

                if r > 0 and plot[r - 1][c] == 1:
                    can_plant = False
      
                if r < rows - 1 and plot[r + 1][c] == 1:
                    can_plant = False
   
                if c > 0 and plot[r][c - 1] == 1:
                    can_plant = False
                    
                if c < cols - 1 and plot[r][c + 1] == 1:
                    can_plant = False
               
                if can_plant:
                    plot[r][c] = 1
                    new_cacti_count += 1
                    
    return new_cacti_count
