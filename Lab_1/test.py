import random

GRID_SIZE = 100
BIOHAZARD_COUNT = 200

COLOR_RESET = "\033[0m"
COLOR_CLEAN = "\033[92m"      # Green
COLOR_BIOHAZARD = "\033[91m"  # Red
COLOR_INACCESSIBLE = "\033[90m"  # Dark Gray
COLOR_AGENT = "\033[94m"      # Blue
COLOR_INFO = "\033[93m"       # Yellow

grid = []
for i in range(GRID_SIZE):
    row = []
    for j in range(GRID_SIZE):
        row.append(0)
    grid.append(row)


def add_inaccessible_area(top, left, height, width):
    i = top
    while i < top + height:
        j = left
        while j < left + width:
            if 0 <= i < GRID_SIZE and 0 <= j < GRID_SIZE:
                grid[i][j] = 2
            j += 1
        i += 1

add_inaccessible_area(10, 10, 15, 20)   # Building
add_inaccessible_area(40, 5, 10, 30)    # Pond
add_inaccessible_area(70, 60, 20, 5)    # Canal


placed = 0
while placed < BIOHAZARD_COUNT:
    x = random.randint(0, GRID_SIZE - 1)
    y = random.randint(0, GRID_SIZE - 1)
    
    if grid[x][y] == 0:  
        grid[x][y] = 1
        placed += 1

agent_x = 5
agent_y = 5


while grid[agent_x][agent_y] != 0:
    agent_x = random.randint(0, GRID_SIZE - 1)
    agent_y = random.randint(0, GRID_SIZE - 1)

grid[agent_x][agent_y] = 3  

def get_cell_symbol(value):
    if value == 0:
        return "."
    elif value == 1:
        return "X"
    elif value == 2:
        return "#"
    elif value == 3:
        return "A"
    return "?"

def get_cell_color(value):
    if value == 0:
        return COLOR_CLEAN
    elif value == 1:
        return COLOR_BIOHAZARD
    elif value == 2:
        return COLOR_INACCESSIBLE
    elif value == 3:
        return COLOR_AGENT
    return COLOR_RESET

def count_cell_type(cell_type):
    count = 0
    i = 0
    while i < GRID_SIZE:
        j = 0
        while j < GRID_SIZE:
            if grid[i][j] == cell_type:
                count += 1
            j += 1
        i += 1
    return count

def calculate_accessible_percentage():
    total_cells = GRID_SIZE * GRID_SIZE
    inaccessible = count_cell_type(2)
    accessible = total_cells - inaccessible
    percentage = (accessible * 100) / total_cells
    return percentage

print("\n" + "="*60)
print("ENVIRONMENT GRID INITIALIZATION")
print("="*60)

print("\nGrid Configuration:")
print(f"  Grid Size: {GRID_SIZE}x{GRID_SIZE} (Total cells: {GRID_SIZE * GRID_SIZE})")
print(f"  Biohazard Count: {BIOHAZARD_COUNT}")

print("\nCell Distribution:")
clean_count = count_cell_type(0)
biohazard_count = count_cell_type(1)
inaccessible_count = count_cell_type(2)
accessible_percentage = calculate_accessible_percentage()

print(f"  Clean Cells: {clean_count}")
print(f"  Biohazard Cells: {biohazard_count}")
print(f"  Inaccessible Cells: {inaccessible_count}")
print(f"  Accessible Area: {accessible_percentage:.2f}%")

print("\nAgent Initialization:")
print(f"  Agent Position: ({agent_x}, {agent_y})")
print(f"  Agent Status: Active")

print("\nBiohazard Positions:")
biohazard_positions = []
for i in range(GRID_SIZE):
    for j in range(GRID_SIZE):
        if grid[i][j] == 1:
            biohazard_positions.append((i, j))

for idx, (x, y) in enumerate(biohazard_positions, 1):
    print(f"  Biohazard {idx}: ({x}, {y})")
print(f"  Total biohazards found: {len(biohazard_positions)}")

print("\nInaccessible Positions:")
inaccessible_positions = []
for i in range(GRID_SIZE):
    for j in range(GRID_SIZE):
        if grid[i][j] == 2:
            inaccessible_positions.append((i, j))

for idx, (x, y) in enumerate(inaccessible_positions, 1):
    print(f"  Inaccessible {idx}: ({x}, {y})")
print(f"  Total inaccessible cells found: {len(inaccessible_positions)}")

print("\nLegend:")
print("  0 = Clean Accessible Area")
print("  1 = Biohazard")
print("  2 = Inaccessible Area")
print("  3 = Agent Position")

print("\n" + "="*60)
print("ENVIRONMENT MAP (First 100x100 cells)")
print("="*60 + "\n")

i = 0
while i < 100:
    j = 0
    while j < 100:
        if i < GRID_SIZE and j < GRID_SIZE:
            cell_value = grid[i][j]
            print(str(cell_value), end=" ")
        j += 1
    print()
    i += 1

print("\n" + "="*60)
print("SAVING FULL GRID TO FILE")
print("="*60 + "\n")

try:
    f = open("campus_map.txt", "w")
    i = 0
    while i < GRID_SIZE:
        j = 0
        row_str = ""
        while j < GRID_SIZE:
            row_str += str(grid[i][j])
            if j < GRID_SIZE - 1:
                row_str += " "
            j += 1
        f.write(row_str + "\n")
        i += 1
    f.close()
    print("✓ Full campus map saved to campus_map.txt")
except:
    print("✗ Error saving file")

print("\n" + "="*60)
print("INITIALIZATION COMPLETE")
print("="*60 + "\n")
