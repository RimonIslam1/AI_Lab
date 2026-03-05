"""
Generate test cases document in table format (matching the provided template)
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
title = doc.add_heading('KuRobo Robot Cleaner System', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_heading('Test Case Specification Document', level=2)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# Define all test cases
test_cases_data = [
    # Performance Tests
    {
        'No': 1,
        'TC_ID': 'TC-P1',
        'Objective': 'To verify initial performance metrics are zero',
        'Prerequisite': 'Performance module is initialized',
        'Steps': '1. Create Performance object\n2. Check objects_collected value\n3. Check steps_taken value',
        'Input': 'None',
        'Expected': 'objects_collected = 0, steps_taken = 0, calculate() returns 0',
        'Module': 'Performance'
    },
    {
        'No': 2,
        'TC_ID': 'TC-P2',
        'Objective': 'To verify performance calculation with collected objects',
        'Prerequisite': 'Performance module initialized',
        'Steps': '1. Set objects_collected = 5\n2. Set steps_taken = 10\n3. Call calculate()',
        'Input': 'objects_collected=5, steps_taken=10',
        'Expected': 'calculate() returns 0.5 (50% efficiency)',
        'Module': 'Performance'
    },
    {
        'No': 3,
        'TC_ID': 'TC-P3',
        'Objective': 'To verify division by zero handling',
        'Prerequisite': 'Performance module initialized',
        'Steps': '1. Set objects_collected = 5\n2. Keep steps_taken = 0\n3. Call calculate()',
        'Input': 'objects_collected=5, steps_taken=0',
        'Expected': 'calculate() returns 0 without error',
        'Module': 'Performance'
    },
    {
        'No': 4,
        'TC_ID': 'TC-P4',
        'Objective': 'To verify perfect collection performance',
        'Prerequisite': 'Performance module initialized',
        'Steps': '1. Set objects_collected = 20\n2. Set steps_taken = 20\n3. Call calculate()',
        'Input': 'objects_collected=20, steps_taken=20',
        'Expected': 'calculate() returns 1.0 (100% efficiency)',
        'Module': 'Performance'
    },
    {
        'No': 5,
        'TC_ID': 'TC-P5',
        'Objective': 'To verify low efficiency calculation',
        'Prerequisite': 'Performance module initialized',
        'Steps': '1. Set objects_collected = 1\n2. Set steps_taken = 50\n3. Call calculate()',
        'Input': 'objects_collected=1, steps_taken=50',
        'Expected': 'calculate() returns 0.02 (2% efficiency)',
        'Module': 'Performance'
    },
    {
        'No': 6,
        'TC_ID': 'TC-P6',
        'Objective': 'To verify multiple performance scenarios',
        'Prerequisite': 'Performance module initialized',
        'Steps': '1. Test scenario 1: 3/5 = 0.6\n2. Test scenario 2: 1/100 = 0.01\n3. Verify each calculation',
        'Input': 'Scenario1: obj=3, steps=5; Scenario2: obj=1, steps=100',
        'Expected': 'Scenario 1: 0.6, Scenario 2: 0.01',
        'Module': 'Performance'
    },
    
    # Environment Tests
    {
        'No': 7,
        'TC_ID': 'TC-E1',
        'Objective': 'To verify environment initialization dimensions',
        'Prerequisite': 'numpy library installed',
        'Steps': '1. Create Environment object\n2. Check ku_campus shape\n3. Verify data type',
        'Input': 'None',
        'Expected': 'Shape should be (80, 100) with dtype=int',
        'Module': 'Environment'
    },
    {
        'No': 8,
        'TC_ID': 'TC-E2',
        'Objective': 'To verify initial environment is all zeros',
        'Prerequisite': 'Environment object created',
        'Steps': '1. Create Environment\n2. Check all cells are 0',
        'Input': 'None',
        'Expected': 'All cells in ku_campus equal 0',
        'Module': 'Environment'
    },
    {
        'No': 9,
        'TC_ID': 'TC-E3',
        'Objective': 'To verify human space creation',
        'Prerequisite': 'Environment object created',
        'Steps': '1. Call create_human_space()\n2. Check region [20:50, 1:20]\n3. Verify all values are 1',
        'Input': 'Region boundaries: [20:50, 1:20]',
        'Expected': 'All cells in region marked as human_space (value=1)',
        'Module': 'Environment'
    },
    {
        'No': 10,
        'TC_ID': 'TC-E4',
        'Objective': 'To verify initial object placement',
        'Prerequisite': 'Environment object created',
        'Steps': '1. Call initial_state()\n2. Check region [1:19, 21:60]\n3. Verify all values are 999',
        'Input': 'Region boundaries: [1:19, 21:60]',
        'Expected': 'All cells marked as object (value=999)',
        'Module': 'Environment'
    },
    {
        'No': 11,
        'TC_ID': 'TC-E5',
        'Objective': 'To verify get_cell_value functionality',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Set cell [10, 20] = HazzardObject.human_space\n2. Call get_cell_value(10, 20)\n3. Compare result',
        'Input': 'Cell position: (10, 20), Value: 1',
        'Expected': 'get_cell_value returns 1',
        'Module': 'Environment'
    },
    {
        'No': 12,
        'TC_ID': 'TC-E6',
        'Objective': 'To verify set_cell_value functionality',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Call set_cell_value(15, 25, 999)\n2. Verify cell [15, 25] = 999',
        'Input': 'Position (15, 25), Value: 999 (object)',
        'Expected': 'Cell updated to 999 successfully',
        'Module': 'Environment'
    },
    {
        'No': 13,
        'TC_ID': 'TC-E7',
        'Objective': 'To verify sequential cell updates',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Set cell [5, 5] = 999\n2. Verify value is 999\n3. Set cell [5, 5] = 0\n4. Verify value is 0',
        'Input': 'Cell [5, 5]: First set to 999, then to 0',
        'Expected': 'Cell updates correctly: 999 → 0',
        'Module': 'Environment'
    },
    {
        'No': 14,
        'TC_ID': 'TC-E8',
        'Objective': 'To verify boundary cell operations',
        'Prerequisite': 'Environment initialized',
        'Steps': '1. Set cell [0, 0] = 1\n2. Set cell [79, 99] = 999\n3. Verify both values',
        'Input': 'Corners: [0,0]=1, [79,99]=999',
        'Expected': 'Both boundary cells updated correctly',
        'Module': 'Environment'
    },
    
    # Perception Tests
    {
        'No': 15,
        'TC_ID': 'TC-PE1',
        'Objective': 'To verify perception identifies human space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = human_space\n2. Call perception(40, 50)\n3. Verify return value',
        'Input': 'Cell [40, 50] = 1 (human_space)',
        'Expected': 'perception() returns 1',
        'Module': 'Perception'
    },
    {
        'No': 16,
        'TC_ID': 'TC-PE2',
        'Objective': 'To verify perception identifies objects',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [35, 45] = object (999)\n2. Call perception(35, 45)\n3. Verify return value',
        'Input': 'Cell [35, 45] = 999 (object)',
        'Expected': 'perception() returns 999',
        'Module': 'Perception'
    },
    {
        'No': 17,
        'TC_ID': 'TC-PE3',
        'Objective': 'To verify perception identifies clean space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [30, 40] = clean (0)\n2. Call perception(30, 40)\n3. Verify return value',
        'Input': 'Cell [30, 40] = 0 (clean)',
        'Expected': 'perception() returns 0',
        'Module': 'Perception'
    },
    {
        'No': 18,
        'TC_ID': 'TC-PE4',
        'Objective': 'To verify perception identifies non-human space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [50, 60] = non_human (0)\n2. Call perception(50, 60)\n3. Verify return value',
        'Input': 'Cell [50, 60] = 0 (non_human)',
        'Expected': 'perception() returns 0',
        'Module': 'Perception'
    },
    {
        'No': 19,
        'TC_ID': 'TC-PE5',
        'Objective': 'To verify perception at multiple locations',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set multiple cells with different values\n2. Call perception at each location\n3. Verify all results',
        'Input': '[10,10]=1, [20,20]=999, [30,30]=0, [40,40]=0',
        'Expected': 'All perceived values match expected values',
        'Module': 'Perception'
    },
    {
        'No': 20,
        'TC_ID': 'TC-PE6',
        'Objective': 'To verify perception after robot movement',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set object at [41, 51]\n2. Move robot to [41, 51]\n3. Call perception at new position',
        'Input': 'Robot movement: (40,50) → (41,51), Cell value: 999',
        'Expected': 'perception() correctly identifies object at new position',
        'Module': 'Perception'
    },
    
    # Collect Action Tests
    {
        'No': 21,
        'TC_ID': 'TC-CA1',
        'Objective': 'To verify collect action removes objects',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = 999 (object)\n2. Position robot at [40, 50]\n3. Call collect_action()\n4. Verify cell = 0',
        'Input': 'Cell [40, 50] = 999 (object)',
        'Expected': 'Cell [40, 50] becomes 0 (clean)',
        'Module': 'Collect Action'
    },
    {
        'No': 22,
        'TC_ID': 'TC-CA2',
        'Objective': 'To verify collect action on non-object cells',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = 1 (human_space)\n2. Position robot at [40, 50]\n3. Call collect_action()\n4. Verify cell unchanged',
        'Input': 'Cell [40, 50] = 1 (human_space)',
        'Expected': 'Cell remains 1 (no change)',
        'Module': 'Collect Action'
    },
    {
        'No': 23,
        'TC_ID': 'TC-CA3',
        'Objective': 'To verify collect action on clean space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = 0 (clean)\n2. Position robot at [40, 50]\n3. Call collect_action()\n4. Verify cell unchanged',
        'Input': 'Cell [40, 50] = 0 (clean)',
        'Expected': 'Cell remains 0',
        'Module': 'Collect Action'
    },
    {
        'No': 24,
        'TC_ID': 'TC-CA4',
        'Objective': 'To verify collect action on non-human space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = 0 (non_human)\n2. Position robot at [40, 50]\n3. Call collect_action()\n4. Verify cell unchanged',
        'Input': 'Cell [40, 50] = 0 (non_human)',
        'Expected': 'Cell remains 0',
        'Module': 'Collect Action'
    },
    {
        'No': 25,
        'TC_ID': 'TC-CA5',
        'Objective': 'To verify collecting multiple objects sequentially',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Place objects at [10,10], [20,20], [30,30]\n2. Visit each position\n3. Call collect_action() at each\n4. Verify all cleaned',
        'Input': 'Objects at: [10,10], [20,20], [30,30]',
        'Expected': 'All objects collected and cells become 0',
        'Module': 'Collect Action'
    },
    {
        'No': 26,
        'TC_ID': 'TC-CA6',
        'Objective': 'To verify collect action is idempotent',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set cell [40, 50] = 999\n2. Call collect_action()\n3. Call collect_action() again\n4. Verify cell = 0',
        'Input': 'Cell [40, 50] = 999 (object)',
        'Expected': 'Both calls result in cell value = 0',
        'Module': 'Collect Action'
    },
    
    # Agent Behavior Tests
    {
        'No': 27,
        'TC_ID': 'TC-AB1',
        'Objective': 'To verify robot initial position',
        'Prerequisite': 'KuRobo initialized with Coordinate(40, 50)',
        'Steps': '1. Create KuRobo with Coordinate(40, 50)\n2. Check position.x and position.y',
        'Input': 'Initial coordinate: (40, 50)',
        'Expected': 'position.x = 40, position.y = 50',
        'Module': 'Agent Behavior'
    },
    {
        'No': 28,
        'TC_ID': 'TC-AB2',
        'Objective': 'To verify position update method',
        'Prerequisite': 'KuRobo initialized',
        'Steps': '1. Create robot at (40, 50)\n2. Call update_position(1, 2)\n3. Verify new position',
        'Input': 'Delta: dx=1, dy=2',
        'Expected': 'New position: (41, 52)',
        'Module': 'Agent Behavior'
    },
    {
        'No': 29,
        'TC_ID': 'TC-AB3',
        'Objective': 'To verify robot cannot move to non-human space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Block all adjacent cells with non_human\n2. Call drive_one_step()\n3. Verify position unchanged',
        'Input': 'Adjacent cells: all non_human (0)',
        'Expected': 'Robot remains at original position',
        'Module': 'Agent Behavior'
    },
    {
        'No': 30,
        'TC_ID': 'TC-AB4',
        'Objective': 'To verify robot can move to human space',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set entire environment to human_space\n2. Call drive_one_step()\n3. Monitor position change',
        'Input': 'Environment: all human_space (1)',
        'Expected': 'Robot may move based on random policy',
        'Module': 'Agent Behavior'
    },
    {
        'No': 31,
        'TC_ID': 'TC-AB5',
        'Objective': 'To verify drive loop completes iterations',
        'Prerequisite': 'KuRobo and Environment initialized',
        'Steps': '1. Set environment to human_space\n2. Call drive() method\n3. Verify no errors occur',
        'Input': 'Environment: human_space, Iterations: 100',
        'Expected': 'Drive loop completes 100 steps without error',
        'Module': 'Agent Behavior'
    },
    
    # Policy Tests
    {
        'No': 32,
        'TC_ID': 'TC-PO1',
        'Objective': 'To verify getRandomMove returns valid move',
        'Prerequisite': 'Policy module initialized',
        'Steps': '1. Create Policy object\n2. Call getRandomMove() 100 times\n3. Verify all are valid moves',
        'Input': 'None',
        'Expected': 'All moves in [RIGHT, LEFT, UP, DOWN]',
        'Module': 'Policy'
    },
    {
        'No': 33,
        'TC_ID': 'TC-PO2',
        'Objective': 'To verify RIGHT move constant',
        'Prerequisite': 'Move constants defined',
        'Steps': '1. Check Move.RIGHT value\n2. Verify equals (0, 1)',
        'Input': 'None',
        'Expected': 'Move.RIGHT == (0, 1)',
        'Module': 'Policy'
    },
    {
        'No': 34,
        'TC_ID': 'TC-PO3',
        'Objective': 'To verify LEFT move constant',
        'Prerequisite': 'Move constants defined',
        'Steps': '1. Check Move.LEFT value\n2. Verify equals (0, -1)',
        'Input': 'None',
        'Expected': 'Move.LEFT == (0, -1)',
        'Module': 'Policy'
    },
    {
        'No': 35,
        'TC_ID': 'TC-PO4',
        'Objective': 'To verify UP move constant',
        'Prerequisite': 'Move constants defined',
        'Steps': '1. Check Move.UP value\n2. Verify equals (-1, 0)',
        'Input': 'None',
        'Expected': 'Move.UP == (-1, 0)',
        'Module': 'Policy'
    },
    {
        'No': 36,
        'TC_ID': 'TC-PO5',
        'Objective': 'To verify DOWN move constant',
        'Prerequisite': 'Move constants defined',
        'Steps': '1. Check Move.DOWN value\n2. Verify equals (1, 0)',
        'Input': 'None',
        'Expected': 'Move.DOWN == (1, 0)',
        'Module': 'Policy'
    },
    
    # Coordinate Tests
    {
        'No': 37,
        'TC_ID': 'TC-CO1',
        'Objective': 'To verify Coordinate initialization',
        'Prerequisite': 'Coordinate class defined',
        'Steps': '1. Create Coordinate(10, 20)\n2. Check x and y values',
        'Input': 'x=10, y=20',
        'Expected': 'coord.x = 10, coord.y = 20',
        'Module': 'Coordinate'
    },
    {
        'No': 38,
        'TC_ID': 'TC-CO2',
        'Objective': 'To verify Coordinate update with positive values',
        'Prerequisite': 'Coordinate object created',
        'Steps': '1. Create Coordinate(10, 20)\n2. Call update(5, 3)\n3. Verify new values',
        'Input': 'Initial: (10, 20), Update: dx=5, dy=3',
        'Expected': 'Updated coordinates: (15, 23)',
        'Module': 'Coordinate'
    },
    {
        'No': 39,
        'TC_ID': 'TC-CO3',
        'Objective': 'To verify Coordinate update with negative values',
        'Prerequisite': 'Coordinate object created',
        'Steps': '1. Create Coordinate(10, 20)\n2. Call update(-5, -3)\n3. Verify new values',
        'Input': 'Initial: (10, 20), Update: dx=-5, dy=-3',
        'Expected': 'Updated coordinates: (5, 17)',
        'Module': 'Coordinate'
    },
    {
        'No': 40,
        'TC_ID': 'TC-CO4',
        'Objective': 'To verify Coordinate update with zero',
        'Prerequisite': 'Coordinate object created',
        'Steps': '1. Create Coordinate(10, 20)\n2. Call update(0, 0)\n3. Verify unchanged',
        'Input': 'Initial: (10, 20), Update: dx=0, dy=0',
        'Expected': 'Coordinates remain: (10, 20)',
        'Module': 'Coordinate'
    }
]

# Create main test cases table
table = doc.add_table(rows=1, cols=9)
table.style = 'Light Grid Accent 1'

# Set header row
header_cells = table.rows[0].cells
header_texts = ['No.', 'Test Case ID', 'Test case Objective', 'Prerequisite', 'Steps', 'Input data', 'Expected Result', 'Actual Result', 'Remarks/Status']
for i, header_text in enumerate(header_texts):
    cell = header_cells[i]
    cell.text = header_text
    # Shade header row blue
    shade_cell(cell, '4472C4')
    # Format header text
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

# Add test case rows
for test_case in test_cases_data:
    row_cells = table.add_row().cells
    row_cells[0].text = str(test_case['No'])
    row_cells[1].text = test_case['TC_ID']
    row_cells[2].text = test_case['Objective']
    row_cells[3].text = test_case['Prerequisite']
    row_cells[4].text = test_case['Steps']
    row_cells[5].text = test_case['Input']
    row_cells[6].text = test_case['Expected']
    row_cells[7].text = ''  # Actual Result (to be filled during testing)
    row_cells[8].text = ''  # Remarks/Status (to be filled during testing)

# Set column widths
widths = [Inches(0.5), Inches(0.8), Inches(1.5), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.5), Inches(1.0), Inches(0.8)]
for row in table.rows:
    for idx, width in enumerate(widths):
        row.cells[idx].width = width

doc.add_page_break()

# Add summary
doc.add_heading('Test Summary', level=1)
summary_table = doc.add_table(rows=1, cols=2)
summary_table.style = 'Light Grid Accent 1'

summary_header = summary_table.rows[0].cells
summary_header[0].text = 'Module'
summary_header[1].text = 'Number of Test Cases'
shade_cell(summary_header[0], '4472C4')
shade_cell(summary_header[1], '4472C4')
for cell in summary_header:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

modules_summary = [
    ('Performance', 6),
    ('Environment', 8),
    ('Perception', 6),
    ('Collect Action', 6),
    ('Agent Behavior', 5),
    ('Policy', 5),
    ('Coordinate', 4)
]

for module, count in modules_summary:
    row = summary_table.add_row().cells
    row[0].text = module
    row[1].text = str(count)

total_row = summary_table.add_row().cells
total_row[0].text = 'TOTAL'
total_row[1].text = str(sum(c for _, c in modules_summary))
for cell in total_row:
    shade_cell(cell, 'D9E8F5')
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

doc.add_paragraph()

# Add notes section
doc.add_heading('Test Execution Instructions', level=1)
doc.add_paragraph('Prerequisites:')
prerequisites = [
    'Python 3.7 or higher',
    'pytest framework (pip install pytest)',
    'numpy library (pip install numpy)',
    'All module files in correct directory structure'
]
for prereq in prerequisites:
    doc.add_paragraph(prereq, style='List Bullet')

doc.add_paragraph()
doc.add_paragraph('Running Tests:')
commands = [
    ('All tests:', 'pytest comprehensive_test_cases.py -v'),
    ('Specific module:', 'pytest comprehensive_test_cases.py::TestPerformance -v'),
    ('Specific test:', 'pytest comprehensive_test_cases.py::TestPerformance::test_initial_performance_is_zero -v')
]
for label, command in commands:
    doc.add_paragraph(f'{label}', style='Heading 4')
    doc.add_paragraph(command, style='List Bullet')

# Save document
output_path = r'd:\3.2\AI Lab\KuRobo_Test_Cases_Formatted.docx'
doc.save(output_path)
print(f"Formatted test cases document saved successfully to: {output_path}")
