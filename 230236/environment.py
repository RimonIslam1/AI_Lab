import matplotlib
import numpy as np
import random

class Environment:
    def __init__(self, rows=80, cols=100, n_objects=50):
        self.rows = rows
        self.cols = cols
        self.area = np.zeros((rows, cols))    
        self.objects = np.zeros((rows, cols))  
       
        self.add_building(10, 15, 15, 20)
        self.add_building(20, 10, 30, 20)
        self.add_building(40, 15, 50, 50)
        self.add_building(60, 10, 70, 20)
        self.add_building(20, 40, 40, 50)
        self.add_building(25, 60, 35, 75)
        self.add_building(45, 60, 55, 75)
        self.add_building(5, 80, 15, 95)
        self.add_building(65, 80, 75, 95)
        self.add_building(35, 25, 45, 35)

        
        lakewidth = 5
        self.area[:, 0:lakewidth] = 1

        
        np.random.seed(2)
        for _ in range(20):
            x, y = np.random.randint(0, rows), np.random.randint(0, cols)
            self.area[x, y] = 1

       
        count = 0
        np.random.seed(2)
        while count < n_objects:
            x, y = np.random.randint(0, rows), np.random.randint(0, cols)
            if self.area[x, y] == 0 and self.objects[x, y] == 0:
                self.objects[x, y] = 1
                count += 1

    def add_building(self, x1, y1, x2, y2):
        x_start, x_end = min(x1, x2), max(x1, x2)
        y_start, y_end = min(y1, y2), max(y1, y2)
        self.area[x_start:x_end, y_start:y_end] = 1

    def is_free(self, x, y):
        return 0 <= x < self.rows and 0 <= y < self.cols and self.area[x, y] == 0

    def has_object(self, x, y):
        return self.objects[x, y] == 1

    def collect_object(self, x, y):
        if self.objects[x, y] == 1:
            self.objects[x, y] = 0
            return True
        return False
    

    def print_console(self):
        for i in range(80):
            for j in range(100):
                print(self.area[i, j], end=" ")
            # print('\n')


    def total_objects(self):
        return int(np.sum(self.objects))
    
    def get_object_count(self):
        """Get remaining objects count"""
        return int(np.sum(self.objects))
    
    def total_objects_in_environment(self):
        """Get total objects in environment"""
        return int(np.sum(self.objects))

    def display(self):
        import matplotlib.pyplot as plt
        plt.figure(figsize=(12, 8))
        plt.imshow(self.area, cmap="Greys", origin="lower")
        obj_coords = np.argwhere(self.objects == 1)
        if len(obj_coords) > 0:
            plt.scatter(obj_coords[:,1], obj_coords[:,0], color='red', marker='o', label='Objects')
        plt.title("Environment Map (Grey=Obstacle, Red=Object)")
        plt.legend()
        plt.show()
