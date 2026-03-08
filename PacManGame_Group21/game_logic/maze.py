import pygame

"""The comments below are for colored walls that are easy to test"""

# class Maze:
#     def __init__(self, matrix, cell_width, cell_height):
#         self.matrix = matrix  # 迷宫矩阵
#         self.cell_width = cell_width  # 单元格宽度
#         self.cell_height = cell_height  # 单元格高度
#         self.wall_color = (255, 255, 255)  # 墙壁颜色

#     def draw(self, surface, y_offset=0):
#         """绘制迷宫，y_offset 是迷宫绘制的 Y 轴起始偏移"""
#         for row_index, row in enumerate(self.matrix):
#             for col_index, cell in enumerate(row):
#                 if cell == 1:  # 如果是墙壁
#                     x = col_index * self.cell_width
#                     y = row_index * self.cell_height + y_offset  # 加入偏移
#                     pygame.draw.rect(surface, self.wall_color, (x, y, self.cell_width, self.cell_height))

"""Haotian Liu, Yuanmeng Zhao"""
class Maze:
    def __init__(self, matrix, cell_width, cell_height):
        self.matrix = matrix 
        self.cell_width = cell_width 
        self.cell_height = cell_height  

    def draw(self, surface, y_offset=0):
        """Paint the maze, but make the walls transparent"""
        # Create a transparent surface the same size as the main canvas
        transparent_layer = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        transparent_layer.fill((0, 0, 0, 0))  # Full transparent background

        for row_index, row in enumerate(self.matrix):
            for col_index, cell in enumerate(row):
                if cell == 1: 
                    x = col_index * self.cell_width
                    y = row_index * self.cell_height + y_offset
                    # Paint the walls using transparent colors
                    wall_color = (255, 255, 255, 0) # RGBA，The last parameter is transparency
                    pygame.draw.rect(transparent_layer, wall_color, (x, y, self.cell_width, self.cell_height))

        # Paint the transparent layer onto the main canvas
        surface.blit(transparent_layer, (0, 0))
