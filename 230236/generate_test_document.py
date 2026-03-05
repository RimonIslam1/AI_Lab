"""
Generate comprehensive test document in DOCX format
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def shade_cell(cell, color):
    """Add shading to a cell"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._element.get_or_add_tcPr().append(shading_elm)


# Create document
doc = Document()

# Add title
title = doc.add_heading('Robot Cleaner System (230236)', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_heading('Test Case Specification Document', level=2)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# Define test cases
test_cases = [
    # Environment Tests (10 tests)
    {
        'No': 1,
        'TC_ID': 'TC-ENV-01',
        'Module': 'Environment',
        'Objective': 'Environment initializes with correct dimensions',
        'Prerequisite': 'Environment class exists',
        'Steps': '1. Create Environment(80, 100)\n2. Check rows and cols\n3. Verify shape',
        'Input': 'rows=80, cols=100',
        'Expected': 'rows=80, cols=100, area shape=(80,100)'
    },
    {
        'No': 2,
        'TC_ID': 'TC-ENV-02',
        'Module': 'Environment',
        'Objective': 'Environment has objects after initialization',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Create Environment\n2. Count total objects\n3. Verify > 0',
        'Input': 'num_objects=50',
        'Expected': 'total_objects > 0'
    },
    {
        'No': 3,
        'TC_ID': 'TC-ENV-03',
        'Module': 'Environment',
        'Objective': 'Boundary positions correctly marked as blocked',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Check is_free(0,0)\n2. Verify result',
        'Input': 'Position (0,0)',
        'Expected': 'is_free returns False'
    },
    {
        'No': 4,
        'TC_ID': 'TC-ENV-04',
        'Module': 'Environment',
        'Objective': 'Object detection works correctly',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Find object position\n2. Call has_object(x,y)\n3. Verify True',
        'Input': 'Object at some position',
        'Expected': 'has_object returns True'
    },
    {
        'No': 5,
        'TC_ID': 'TC-ENV-05',
        'Module': 'Environment',
        'Objective': 'Object collection removes object',
        'Prerequisite': 'Environment with objects',
        'Steps': '1. Find object\n2. Call collect_object(x,y)\n3. Verify removed',
        'Input': 'Object position',
        'Expected': 'Object removed, objects[x,y]=0'
    },
    {
        'No': 6,
        'TC_ID': 'TC-ENV-06',
        'Module': 'Environment',
        'Objective': 'Collecting at empty position returns False',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Find free position\n2. Call collect_object\n3. Verify False',
        'Input': 'Empty position',
        'Expected': 'collect_object returns False'
    },
    {
        'No': 7,
        'TC_ID': 'TC-ENV-07',
        'Module': 'Environment',
        'Objective': 'Object count decreases after collection',
        'Prerequisite': 'Environment with objects',
        'Steps': '1. Get initial count\n2. Collect object\n3. Get new count',
        'Input': '1 collection',
        'Expected': 'new_count = initial_count - 1'
    },
    {
        'No': 8,
        'TC_ID': 'TC-ENV-08',
        'Module': 'Environment',
        'Objective': 'Area remains free after object collection',
        'Prerequisite': 'Environment with objects',
        'Steps': '1. Collect object\n2. Check is_free\n3. Verify True',
        'Input': 'Object position',
        'Expected': 'is_free returns True after collection'
    },
    {
        'No': 9,
        'TC_ID': 'TC-ENV-09',
        'Module': 'Environment',
        'Objective': 'Total objects consistent after collection',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Collect 5 objects\n2. Check count',
        'Input': '5 collections',
        'Expected': 'Count decreases by 5'
    },
    {
        'No': 10,
        'TC_ID': 'TC-ENV-10',
        'Module': 'Environment',
        'Objective': 'All objects can be collected',
        'Prerequisite': 'Environment with objects',
        'Steps': '1. Collect all objects\n2. Verify final count',
        'Input': 'All positions',
        'Expected': 'total_objects = 0'
    },
    
    # Perception Tests (6 tests)
    {
        'No': 11,
        'TC_ID': 'TC-PER-01',
        'Module': 'Perception',
        'Objective': 'Perception detects free positions',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Sense free position\n2. Check result',
        'Input': 'Free position',
        'Expected': 'Returns "FREE"'
    },
    {
        'No': 12,
        'TC_ID': 'TC-PER-02',
        'Module': 'Perception',
        'Objective': 'Perception detects blocked positions',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Sense blocked position\n2. Check result',
        'Input': 'Blocked position (0,0)',
        'Expected': 'Returns "BLOCKED"'
    },
    {
        'No': 13,
        'TC_ID': 'TC-PER-03',
        'Module': 'Perception',
        'Objective': 'Perception detects objects',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Sense object position\n2. Check result',
        'Input': 'Position with object',
        'Expected': 'Returns True'
    },
    {
        'No': 14,
        'TC_ID': 'TC-PER-04',
        'Module': 'Perception',
        'Objective': 'Perception identifies empty positions',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Sense empty position\n2. Check result',
        'Input': 'Free, empty position',
        'Expected': 'Returns False'
    },
    {
        'No': 15,
        'TC_ID': 'TC-PER-05',
        'Module': 'Perception',
        'Objective': 'Get valid moves from position',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Call get_valid_moves\n2. Check moves',
        'Input': 'Position, visited set',
        'Expected': 'Returns list of valid moves'
    },
    {
        'No': 16,
        'TC_ID': 'TC-PER-06',
        'Module': 'Perception',
        'Objective': 'Valid moves have correct format',
        'Prerequisite': 'Perception initialized',
        'Steps': '1. Get moves\n2. Check format (x,y,dir)',
        'Input': 'Position',
        'Expected': 'Each move is (x, y, direction)'
    },
    
    # Action Tests (6 tests)
    {
        'No': 17,
        'TC_ID': 'TC-ACT-01',
        'Module': 'Action',
        'Objective': 'Action collects object',
        'Prerequisite': 'Action initialized with objects',
        'Steps': '1. Call collect(x,y)\n2. Verify object removed',
        'Input': 'Object position',
        'Expected': 'Returns True, object removed'
    },
    {
        'No': 18,
        'TC_ID': 'TC-ACT-02',
        'Module': 'Action',
        'Objective': 'Cannot collect non-existent object',
        'Prerequisite': 'Action initialized',
        'Steps': '1. Call collect at empty\n2. Check result',
        'Input': 'Empty position',
        'Expected': 'Returns False'
    },
    {
        'No': 19,
        'TC_ID': 'TC-ACT-03',
        'Module': 'Action',
        'Objective': 'Robot moves successfully',
        'Prerequisite': 'Action initialized',
        'Steps': '1. Call move to free pos\n2. Verify success',
        'Input': 'Free adjacent position',
        'Expected': 'Returns (True, new_pos)'
    },
    {
        'No': 20,
        'TC_ID': 'TC-ACT-04',
        'Module': 'Action',
        'Objective': 'Cannot move to blocked position',
        'Prerequisite': 'Action initialized',
        'Steps': '1. Try move to blocked\n2. Check result',
        'Input': 'Blocked position',
        'Expected': 'Returns (False, current_pos)'
    },
    {
        'No': 21,
        'TC_ID': 'TC-ACT-05',
        'Module': 'Action',
        'Objective': 'Choose move from valid moves',
        'Prerequisite': 'Action initialized',
        'Steps': '1. Provide valid moves\n2. Choose one',
        'Input': 'List of valid moves',
        'Expected': 'Returns one move'
    },
    {
        'No': 22,
        'TC_ID': 'TC-ACT-06',
        'Module': 'Action',
        'Objective': 'Return None for empty moves',
        'Prerequisite': 'Action initialized',
        'Steps': '1. Provide empty list\n2. Choose move',
        'Input': 'Empty list',
        'Expected': 'Returns None'
    },
    
    # Performance Tests (12 tests)
    {
        'No': 23,
        'TC_ID': 'TC-PERF-01',
        'Module': 'Performance',
        'Objective': 'Performance initializes to zero',
        'Prerequisite': 'Performance class exists',
        'Steps': '1. Create Performance()\n2. Check values',
        'Input': 'None',
        'Expected': 'All counts = 0'
    },
    {
        'No': 24,
        'TC_ID': 'TC-PERF-02',
        'Module': 'Performance',
        'Objective': 'Set total objects',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Call set_total_objects(50)\n2. Verify',
        'Input': '50',
        'Expected': 'total_objects = 50'
    },
    {
        'No': 25,
        'TC_ID': 'TC-PERF-03',
        'Module': 'Performance',
        'Objective': 'Add collected count',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Call add_collected()\n2. Check count',
        'Input': '1 collection',
        'Expected': 'objects_collected = 1'
    },
    {
        'No': 26,
        'TC_ID': 'TC-PERF-04',
        'Module': 'Performance',
        'Objective': 'Add move count',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Call add_move()\n2. Check count',
        'Input': '1 move',
        'Expected': 'total_moves = 1'
    },
    {
        'No': 27,
        'TC_ID': 'TC-PERF-05',
        'Module': 'Performance',
        'Objective': 'Efficiency with zero moves',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Calculate efficiency\n2. Check result',
        'Input': '0 moves',
        'Expected': 'efficiency = 0.0'
    },
    {
        'No': 28,
        'TC_ID': 'TC-PERF-06',
        'Module': 'Performance',
        'Objective': 'Calculate efficiency correctly',
        'Prerequisite': 'Performance with data',
        'Steps': '1. Set 20 collected, 50 moves\n2. Calculate',
        'Input': '20/50',
        'Expected': 'efficiency = 40.0%'
    },
    {
        'No': 29,
        'TC_ID': 'TC-PERF-07',
        'Module': 'Performance',
        'Objective': 'Success rate with zero objects',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Calculate success rate\n2. Check',
        'Input': '0 objects',
        'Expected': 'success_rate = 0.0'
    },
    {
        'No': 30,
        'TC_ID': 'TC-PERF-08',
        'Module': 'Performance',
        'Objective': 'Calculate success rate correctly',
        'Prerequisite': 'Performance with data',
        'Steps': '1. Set 30/50 objects\n2. Calculate',
        'Input': '30/50',
        'Expected': 'success_rate = 60.0%'
    },
    {
        'No': 31,
        'TC_ID': 'TC-PERF-09',
        'Module': 'Performance',
        'Objective': 'Get report dictionary',
        'Prerequisite': 'Performance with data',
        'Steps': '1. Call get_report()\n2. Check fields',
        'Input': 'None',
        'Expected': 'Contains all required fields'
    },
    {
        'No': 32,
        'TC_ID': 'TC-PERF-10',
        'Module': 'Performance',
        'Objective': 'Perfect score (100%)',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Set equal collected/moves\n2. Calculate',
        'Input': '50 collected, 50 moves',
        'Expected': 'efficiency = 100.0%'
    },
    {
        'No': 33,
        'TC_ID': 'TC-PERF-11',
        'Module': 'Performance',
        'Objective': 'Low efficiency score',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Set 1/100\n2. Calculate efficiency',
        'Input': '1/100',
        'Expected': 'efficiency = 1.0%'
    },
    {
        'No': 34,
        'TC_ID': 'TC-PERF-12',
        'Module': 'Performance',
        'Objective': 'Multiple operations update correctly',
        'Prerequisite': 'Performance initialized',
        'Steps': '1. Multiple add calls\n2. Verify totals',
        'Input': 'Multiple operations',
        'Expected': 'Counts updated correctly'
    },
    
    # Robot Agent Tests (14 tests)
    {
        'No': 35,
        'TC_ID': 'TC-ROBOT-01',
        'Module': 'RobotAgent',
        'Objective': 'Robot initializes at valid position',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Create robot\n2. Check position\n3. Verify free',
        'Input': 'Environment',
        'Expected': 'Robot at free position'
    },
    {
        'No': 36,
        'TC_ID': 'TC-ROBOT-02',
        'Module': 'RobotAgent',
        'Objective': 'Initial position in visited set',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Check visited set',
        'Input': 'Robot position',
        'Expected': '(x,y) in visited'
    },
    {
        'No': 37,
        'TC_ID': 'TC-ROBOT-03',
        'Module': 'RobotAgent',
        'Objective': 'Performance tracking initialized',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Get report\n2. Check fields',
        'Input': 'None',
        'Expected': 'All fields present'
    },
    {
        'No': 38,
        'TC_ID': 'TC-ROBOT-04',
        'Module': 'RobotAgent',
        'Objective': 'Robot collects object if present',
        'Prerequisite': 'RobotAgent at object',
        'Steps': '1. Place object\n2. Collect\n3. Verify',
        'Input': 'Object position',
        'Expected': 'Object collected'
    },
    {
        'No': 39,
        'TC_ID': 'TC-ROBOT-05',
        'Module': 'RobotAgent',
        'Objective': 'No collection without object',
        'Prerequisite': 'RobotAgent at empty',
        'Steps': '1. Collect at empty\n2. Verify False',
        'Input': 'Empty position',
        'Expected': 'Returns False'
    },
    {
        'No': 40,
        'TC_ID': 'TC-ROBOT-06',
        'Module': 'RobotAgent',
        'Objective': 'Move one step executes',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Call move_one_step()\n2. Check result',
        'Input': 'None',
        'Expected': 'Returns boolean'
    },
    {
        'No': 41,
        'TC_ID': 'TC-ROBOT-07',
        'Module': 'RobotAgent',
        'Objective': 'Position updates after successful move',
        'Prerequisite': 'RobotAgent with moves',
        'Steps': '1. Record position\n2. Move\n3. Compare',
        'Input': 'None',
        'Expected': 'Position changed'
    },
    {
        'No': 42,
        'TC_ID': 'TC-ROBOT-08',
        'Module': 'RobotAgent',
        'Objective': 'Edge detection works',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Place at edge\n2. Check is_at_edge()',
        'Input': 'Edge position',
        'Expected': 'Returns True'
    },
    {
        'No': 43,
        'TC_ID': 'TC-ROBOT-09',
        'Module': 'RobotAgent',
        'Objective': 'Visited positions tracked',
        'Prerequisite': 'RobotAgent moving',
        'Steps': '1. Move steps\n2. Check visited count',
        'Input': 'Multiple moves',
        'Expected': 'Visited count increases'
    },
    {
        'No': 44,
        'TC_ID': 'TC-ROBOT-10',
        'Module': 'RobotAgent',
        'Objective': 'Steps logged',
        'Prerequisite': 'RobotAgent moving',
        'Steps': '1. Move steps\n2. Get log\n3. Verify',
        'Input': 'Multiple moves',
        'Expected': 'Log has entries'
    },
    {
        'No': 45,
        'TC_ID': 'TC-ROBOT-11',
        'Module': 'RobotAgent',
        'Objective': 'Simulation runs successfully',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Call run_simulation(20)\n2. Check result',
        'Input': 'max_steps=20',
        'Expected': 'Returns step list'
    },
    {
        'No': 46,
        'TC_ID': 'TC-ROBOT-12',
        'Module': 'RobotAgent',
        'Objective': 'Performance report after simulation',
        'Prerequisite': 'Simulation run',
        'Steps': '1. Get report\n2. Verify fields',
        'Input': 'None',
        'Expected': 'All metrics present'
    },
    {
        'No': 47,
        'TC_ID': 'TC-ROBOT-13',
        'Module': 'RobotAgent',
        'Objective': 'Get steps log returns list',
        'Prerequisite': 'Simulation run',
        'Steps': '1. Call get_steps_log()\n2. Check type',
        'Input': 'None',
        'Expected': 'Returns list'
    },
    {
        'No': 48,
        'TC_ID': 'TC-ROBOT-14',
        'Module': 'RobotAgent',
        'Objective': 'Multiple simulations work',
        'Prerequisite': 'RobotAgent created',
        'Steps': '1. Run first sim\n2. Run second\n3. Compare',
        'Input': 'Two simulations',
        'Expected': 'Results accumulate'
    },
]

# Create main test cases table
table = doc.add_table(rows=1, cols=9)
table.style = 'Light Grid Accent 1'

# Set header row
header_cells = table.rows[0].cells
headers = ['No.', 'Test Case ID', 'Module', 'Objective', 'Prerequisite', 'Steps', 'Input', 'Expected Result', 'Status']

for i, header_text in enumerate(headers):
    cell = header_cells[i]
    cell.text = header_text
    shade_cell(cell, '4472C4')
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(10)

# Add test case rows
for test_case in test_cases:
    row_cells = table.add_row().cells
    row_cells[0].text = str(test_case['No'])
    row_cells[1].text = test_case['TC_ID']
    row_cells[2].text = test_case['Module']
    row_cells[3].text = test_case['Objective']
    row_cells[4].text = test_case['Prerequisite']
    row_cells[5].text = test_case['Steps']
    row_cells[6].text = test_case['Input']
    row_cells[7].text = test_case['Expected']
    row_cells[8].text = ''  # Status (to be filled)

# Set column widths
widths = [Inches(0.4), Inches(0.8), Inches(0.8), Inches(1.3), Inches(1.0), Inches(1.2), Inches(0.9), Inches(1.3), Inches(0.8)]
for row in table.rows:
    for idx, width in enumerate(widths):
        row.cells[idx].width = width

doc.add_page_break()

# Add summary
doc.add_heading('Test Summary', level=1)
summary_data = [
    ('Environment', 10),
    ('Perception', 6),
    ('Action', 6),
    ('Performance', 12),
    ('Robot Agent', 14),
]

summary_table = doc.add_table(rows=1, cols=2)
summary_table.style = 'Light Grid Accent 1'

summary_header = summary_table.rows[0].cells
summary_header[0].text = 'Module'
summary_header[1].text = 'Test Cases'

shade_cell(summary_header[0], '4472C4')
shade_cell(summary_header[1], '4472C4')

for cell in summary_header:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

for module, count in summary_data:
    row = summary_table.add_row().cells
    row[0].text = module
    row[1].text = str(count)

total_row = summary_table.add_row().cells
total_row[0].text = 'TOTAL'
total_row[1].text = str(sum(c for _, c in summary_data))

for cell in total_row:
    shade_cell(cell, 'D9E8F5')
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

doc.add_page_break()

# Add instructions
doc.add_heading('Testing Instructions', level=1)

doc.add_heading('Setup', level=2)
setup_steps = [
    'Python 3.7 or higher installed',
    'All module files in 230236 directory',
    'Run: python run_all_tests.py'
]
for step in setup_steps:
    doc.add_paragraph(step, style='List Bullet')

doc.add_heading('Running Tests', level=2)
commands = [
    ('All tests:', 'python run_all_tests.py'),
    ('Environment tests:', 'python test_environment.py'),
    ('Perception/Action tests:', 'python test_action_perception.py'),
    ('Performance tests:', 'python test_performance.py'),
    ('Robot Agent tests:', 'python test_mainrobo.py'),
]

for label, cmd in commands:
    doc.add_paragraph(label, style='Heading 4')
    doc.add_paragraph(cmd, style='List Bullet')

# Save document
output_path = r'd:\3.2\AI Lab\230236\Test_Cases_230236.docx'
doc.save(output_path)
print(f"✓ Test document generated: {output_path}")
