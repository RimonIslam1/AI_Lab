"""
Performance Module - Tracks and calculates robot performance metrics
Simple and clear implementation
"""


class Performance:
    """Tracks robot performance metrics"""
    
    def __init__(self):
        """Initialize performance tracking"""
        self.objects_collected = 0
        self.total_moves = 0
        self.total_objects = 0
    
    def set_total_objects(self, total):
        """Set the total objects in environment"""
        self.total_objects = total
    
    def add_collected(self):
        """Add one object to collected count"""
        self.objects_collected += 1
    
    def add_move(self):
        """Add one move to total moves"""
        self.total_moves += 1
    
    def calculate_efficiency(self):
        """Calculate collection efficiency as percentage"""
        if self.total_objects == 0:
            return 0.0
        
        if self.total_moves == 0:
            return 0.0
        
        efficiency = (self.objects_collected / self.total_moves) * 100
        return round(efficiency, 2)
    
    def calculate_success_rate(self):
        """Calculate success rate (collected / total objects)"""
        if self.total_objects == 0:
            return 0.0
        
        success = (self.objects_collected / self.total_objects) * 100
        return round(success, 2)
    
    def get_report(self):
        """Get performance report as dictionary"""
        return {
            'objects_collected': self.objects_collected,
            'total_objects': self.total_objects,
            'total_moves': self.total_moves,
            'efficiency': self.calculate_efficiency(),
            'success_rate': self.calculate_success_rate()
        }
    
    def print_report(self):
        """Print performance report"""
        report = self.get_report()
        print("\n=== PERFORMANCE REPORT ===")
        print(f"Objects Collected: {report['objects_collected']}")
        print(f"Total Objects: {report['total_objects']}")
        print(f"Total Moves: {report['total_moves']}")
        print(f"Efficiency: {report['efficiency']}%")
        print(f"Success Rate: {report['success_rate']}%")
        print("==========================\n")
