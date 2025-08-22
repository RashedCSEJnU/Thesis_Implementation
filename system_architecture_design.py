import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis('off')

# Define colors
colors = {
    'wsn': '#E8F4F8',
    'data': '#F0F8E8', 
    'drl': '#F8E8E8',
    'power': '#F8F0E8',
    'energy': '#E8E8F8',
    'sub_module': '#FFFFFF',
    'border': '#2C3E50',
    'arrow': '#34495E'
}

# Helper function to create rounded rectangles
def create_module_box(ax, x, y, width, height, title, details, color, text_color='black'):
    # Main box
    box = FancyBboxPatch(
        (x, y), width, height,
        boxstyle="round,pad=0.1",
        facecolor=color,
        edgecolor=colors['border'],
        linewidth=2.5
    )
    ax.add_patch(box)
    
    # Title
    ax.text(x + width/2, y + height - 0.25, title, 
            fontsize=28, fontweight='bold', ha='center', va='center', color=text_color)
    
    # Details
    detail_text = '\n'.join(details)
    ax.text(x + width/2, y + height/2 - 0.1, detail_text,
            fontsize=15, ha='center', va='center', color=text_color,
            wrap=True)

# Helper function to create sub-module boxes
def create_sub_module_box(ax, x, y, width, height, title, color):
    sub_box = FancyBboxPatch(
        (x, y), width, height,
        boxstyle="round,pad=0.05",
        facecolor=color,
        edgecolor=colors['border'],
        linewidth=1.5
    )
    ax.add_patch(sub_box)
    ax.text(x + width/2, y + height/2, title, 
            fontsize=15, fontweight='bold', ha='center', va='center')

# Helper function to create unidirectional arrows
def create_arrow(ax, start, end, label='', color=colors['arrow'], offset_x=0.0, offset_y=0.0):
    arrow = ConnectionPatch(start, end, "data", "data",
                          arrowstyle='->', shrinkA=8, shrinkB=8,
                          color=color, linewidth=2.5)
    ax.add_patch(arrow)
    
    # Add label if provided
    if label:
        mid_x = (start[0] + end[0]) / 2 + offset_x
        mid_y = (start[1] + end[1]) / 2 + offset_y
        ax.text(mid_x, mid_y, label, fontsize=12, ha='center', va='center',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8),
                fontweight='bold')

# WSN Module (Top Left) - Slightly reduced width
wsn_details = [
    '',
    '• Node deployment & topology',
    '• Neighbor discovery',
    '• Cluster head selection',
    '• Cluster Formation',
]
create_module_box(ax, 0.5, 7.5, 3, 2, '\nWSN Module\n', wsn_details, colors['wsn'])

# Data Processing Module (Top Right) - Slightly reduced width
data_details = [
    '',
    '',
    '',
    '• Data collection & filtering',
    '• Data aggregation',
    '• Priority-based transmission',
]
create_module_box(ax, 8.3, 7.5, 3.4, 2, '\n\nData Processing\nModule\n', data_details, colors['data'])

# DRL Module (Center - Main Controller) - Adjusted for better sub-module placement
drl_details = [
    '',  # Empty lines to push text below sub-modules
    '',
    '',
    '',
    '',
    '',
    '',
    '• State analysis',
    '• Optimal action selection'
]
create_module_box(ax, 4.2, 4, 3.6, 2.8, '\nDRL Module\n', drl_details, colors['drl'])

# Sub-modules inside DRL Module - Moved down to avoid text overlap
create_sub_module_box(ax, 4.5, 5.6, 1.4, 0.4, 'Policy Network', colors['sub_module'])
create_sub_module_box(ax, 6.1, 5.6, 1.4, 0.4, 'Target Network', colors['sub_module'])
create_sub_module_box(ax, 4.5, 5.0, 3, 0.4, 'Experience Replay Buffer', colors['sub_module'])

# Power Saving Module (Bottom Left) - Slightly reduced width
power_details = [
    '',
    '',
    '',
    '• Intelligent sleep scheduling',
    '• Activity control',
    '• Wake-up coordination',
]
create_module_box(ax, 0.5, 1, 3.2, 2, '\n\nPower Saving\nModule\n', power_details, colors['power'])

# Energy Management Module (Bottom Right) - Slightly reduced width
energy_details = [
    '',
    '',
    '',
    '• Energy consumption monitoring',
    '• Performance metrics',
    '• Real-time feedback'
]
create_module_box(ax, 8.3, 1, 3.5, 2, '\n\nEnergy Management\nModule\n', energy_details, colors['energy'])

# Create unidirectional arrows between modules with improved labels

# WSN -> DRL: Network State Information
create_arrow(ax, (2.5, 7.5), (4.8, 6.5), 'Network State\nInformation', offset_x=-0.2, offset_y=-0.2)

# Data Processing -> DRL: Processed Data & Priorities
create_arrow(ax, (9.5, 7.5), (7.2, 6.5), 'Processed Data\n& Priorities', offset_x=0.6, offset_y=-0.2)

# DRL -> Power Saving: Sleep/Wake Commands
create_arrow(ax, (4.8, 4), (2.5, 3.2), 'Sleep Commands', offset_x=0.6, offset_y=-0.1)

# DRL -> Energy Management: Routing Decisions & Control Signals
create_arrow(ax, (7, 4), (9.5, 3.2), 'Smart Routing\n& Energy Control', offset_x=-0.2, offset_y=-0.2)

# Energy Management -> DRL: Reward & Feedback
create_arrow(ax, (9.5, 3.5), (7.5, 5), 'Reward Signal\n& Feedback', offset_x=0.4, offset_y=0.4)

# WSN -> Power Saving: Node Activity Status
create_arrow(ax, (2.5, 7.3), (2.5, 3.2), 'Node Activity\nStatus', offset_x=-0.6, offset_y=0.0)

# WSN -> Data Processing: Network Topology
create_arrow(ax, (3.7, 8.5), (8.3, 8.5), 'Network Topology\n& Cluster Info', offset_x=0.0, offset_y=0.3)

# Power Saving -> Energy Management: Energy Consumption Reports (corrected direction)
create_arrow(ax, (3.7, 2), (8.3, 2), 'Energy Consumption\nReports', offset_x=0.0, offset_y=0.3)

plt.tight_layout()
plt.savefig('/home/ishtiyak/Desktop/Thesis/MatLab/All figures/PSR_DRL_System_Architecture_Refined.png', 
            dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig('/home/ishtiyak/Desktop/Thesis/MatLab/All figures/PSR_DRL_System_Architecture_Refined.pdf', 
            dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

print("Refined system architecture diagram has been generated successfully!")
print("Files saved:")
print("- PSR_DRL_System_Architecture_Refined.png/pdf")
print("- PSR_DRL_Flow_Diagram.png/pdf")
