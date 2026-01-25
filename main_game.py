import pygame
import pygame_gui
import sys
from enums import State, MapMode

import numpy as np

from typing import Tuple, Optional
from python_algorithms.a_star_solver import AStarSolver
import time

RGB_WHT = (255, 255, 255)
RGB_BLK = (0, 0, 0)
RGB_RED = (255, 0, 0)
RGB_GRN = (0, 255, 0)
RGB_BLU = (0, 0, 255)
RGB_YLW = (255, 255, 0)
RGB_CYN = (0, 255, 255)
RGB_GRY = (100, 100, 100)

class MainGame:
    def __init__(self):
        # pygame stuff
        pygame.init()
        self.window_size = (800, 600)
        self.screen = pygame.display.set_mode(self.window_size)
        self.ui_manager = pygame_gui.UIManager(self.window_size)
        self.clock = pygame.time.Clock() 



        # State tracker
        self.state = State.MENU
        self.map_mode = MapMode.DRAW

        self.frontier = set()
        self.visited = set()

        # TODO: Menu mode UI.
        self.start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((350, 450), (100, 50)),
            text='Go To Draw Mode.',
            manager=self.ui_manager
        )

        # --- Section 1: Grid Dimensions (Y=100) ---
        self.num_rows_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((200, 100), (100, 30)),
            text="Number of Rows:",
            manager=self.ui_manager
        )
        self.num_rows = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((310, 100), (100, 30)),
            manager=self.ui_manager
        )

        self.num_cols_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((450, 100), (100, 30)),
            text="Number of Cols:",
            manager=self.ui_manager
        )
        self.num_cols = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((560, 100), (100, 30)),
            manager=self.ui_manager
        )

        # --- Section 2: Start Position (Y=200) ---
        self.start_row_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((200, 200), (100, 30)),
            text="Start Row:",
            manager=self.ui_manager
        )
        self.start_row = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((310, 200), (100, 30)),
            manager=self.ui_manager
        )

        self.start_col_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((450, 200), (100, 30)),
            text="Start Col:",
            manager=self.ui_manager
        )
        self.start_col = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((560, 200), (100, 30)),
            manager=self.ui_manager
        )

        # --- Section 3: End Position (Y=300) ---
        self.end_row_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((200, 300), (100, 30)),
            text="End Row:",
            manager=self.ui_manager
        )
        self.end_row = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((310, 300), (100, 30)),
            manager=self.ui_manager
        )

        self.end_col_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((450, 300), (100, 30)),
            text="End Col:",
            manager=self.ui_manager
        )
        self.end_col = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((560, 300), (100, 30)),
            manager=self.ui_manager
        )

        # TODO: Map mode UI.
        self.run_sim_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((350, 540), (100, 50)),
            text='Run Simulation',
            manager=self.ui_manager
        )
        self.run_sim_button.hide()
        
        # Planning parameters
        self.start_point: Tuple[int, int] = (0, 0)
        self.end_point: Tuple[int, int] = (5, 3)
        
        self.grid: np.ndarray = np.zeros((1,1))
        self.grid_buttons = {} # Map (row_col) --> button

        self.solver = AStarSolver(start=self.start_point, end=self.end_point, grid=self.grid)
        # TODO: Planning mode viz parameters

        self.setup()

    def setup(self):
        pygame.display.set_caption("Path Planning Playground")
        self.run_loop()

    def from_menu_to_map(self) -> None:
        print("Switching to MAP Mode!")
        print(f"Input 1: {self.num_rows.get_text()}")
        print(f"Input 2: {self.num_cols.get_text()}")

        if not self.num_rows.get_text().isnumeric() or not self.num_cols.get_text().isnumeric():
            print('Invalid grid-size input.')
            return
        

        self.grid = np.zeros((int(self.num_rows.get_text()), int(self.num_cols.get_text())))
        grid_size = np.shape(self.grid)

        if not self.start_row.get_text().isnumeric() or not self.start_col.get_text().isnumeric():
            print('Invalid start row/col input.')
            return
        start_row = int(self.start_row.get_text())
        start_col = int(self.start_col.get_text())
        if not 0 <= start_row < grid_size[0] or not 0 <= start_col < grid_size[1]:
            print('Start point outside grid')
            return
        self.start_point = (start_row, start_col)

        if not self.end_row.get_text().isnumeric() or not self.end_col.get_text().isnumeric():
            print('Invalid end row/col input.')
            return
        end_row = int(self.end_row.get_text())
        end_col = int(self.end_col.get_text())
        if not 0 <= end_row < grid_size[0] or not 0 <= end_col < grid_size[1]:
            print('End point outside grid')
            return
        self.end_point = (end_row, end_col)


        self.state = State.MAP
        # Hide Menu UI
        self.start_button.hide()
        self.num_rows_label.hide()
        self.num_cols_label.hide()
        self.num_rows.hide()
        self.num_cols.hide()
        self.start_row_label.hide()
        self.start_col_label.hide()
        self.end_row_label.hide()
        self.end_col_label.hide()
        self.start_row.hide()
        self.start_col.hide()
        self.end_row.hide()
        self.end_col.hide()

        # Show Map Mode UI 
        # self.create_grid_buttons()
        self.run_sim_button.show()

    def from_map_to_loop(self) -> None:
        print("Switching to LOOP Mode!")
        self.state = State.LOOP
        self.run_sim_button.hide()
        # TODO: Hide grid buttons? Or keep them visually but disable interaction?
        # For now, let's keep them but ignore clicks in LOOP state (handled by loop state check).

        self.solver = AStarSolver(grid=self.grid, start=self.start_point, end=self.end_point)
        
    def draw_grid(self, just_visited: Optional[Tuple[int, int]] = None) -> None:
        # Viz parameters
        rows, cols = self.grid.shape

        # TODO: Move it out of here.
        scaling = 0.75

        cell_w = scaling*self.window_size[0] / cols
        cell_h = scaling*self.window_size[1] / rows

        left_edge = (self.window_size[0] - cell_w * cols) / 2
        top_edge = (self.window_size[1] - cell_h * rows) / 2

        for r in range(rows):
            for c in range(cols):
                # Mark the start and goals here.
                if (r, c) == self.start_point:
                    color_to_use = RGB_GRN
                elif (r, c) == self.end_point:
                    color_to_use = RGB_BLU
                elif self.grid[r, c] == 1:
                    color_to_use = RGB_BLK
                elif (r, c) in self.frontier:
                    color_to_use = RGB_YLW
                elif (r,c) in self.visited:
                    if (r, c) == just_visited:
                        color_to_use = RGB_CYN
                    else:
                        color_to_use = RGB_GRY
                else:
                    color_to_use = RGB_WHT
                # TODO: Fancy graphic if they're the same? 

                # rect: (left, top, width, height)
                rect = pygame.Rect(left_edge + c * cell_w, top_edge + r * cell_h, cell_w, cell_h)
                
                # Draw cell background (white for empty)
                pygame.draw.rect(self.screen, color_to_use, rect)
                # Draw cell border (black)
                pygame.draw.rect(self.screen, RGB_BLK, rect, 1)
        

    def run_loop(self):
        running = True
        while running:
            time_delta = self.clock.tick(60)/1000.0
            
            # --- Event Handling ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                # Global UI event processing
                self.ui_manager.process_events(event)
                
                # State-specific event handling
                if self.state == State.MENU:
                    if event.type == pygame_gui.UI_BUTTON_PRESSED:
                        if event.ui_element == self.start_button:
                            # Switch UI to map mode.
                            #TODO: Eventually add MENU <--> MAP <--> SIM movement.
                            self.from_menu_to_map()

                            
                elif self.state == State.MAP:
                    # Handle draw mode input
                    if event.type == pygame_gui.UI_BUTTON_PRESSED:
                        if event.ui_element == self.run_sim_button:
                            self.from_map_to_loop()
                        elif event.ui_element in self.grid_buttons:
                            r, c = self.grid_buttons[event.ui_element]
                            self.on_grid_clicked(r, c)

            # --- Logic Updates ---
            self.ui_manager.update(time_delta)
            
            if self.state == State.LOOP:
                # Update simulation steps
                pass

            # --- Drawing ---
            self.screen.fill((0, 0, 0)) # Clear screen

            if self.state == State.MENU:
                self.ui_manager.draw_ui(self.screen)
            
            elif self.state == State.MAP:
                self.draw_grid()
                # Draw UI on top if needed (e.g. valid buttons)
                self.ui_manager.draw_ui(self.screen)

            else:
                output = self.solver.solve()

                self.visited.add(output.just_visited)
                if output.just_visited in self.frontier:
                    self.frontier.remove(output.just_visited)
                for succ in output.new_frontier:
                    if succ not in self.visited:
                        self.frontier.add(succ)
                self.draw_grid(output.just_visited)
                self.ui_manager.draw_ui(self.screen)
                if output.finished:
                    print("Goal reached!")
                    time.sleep(999)
                time.sleep(0.5)

            pygame.display.flip()
            
        # Clean up
        pygame.quit()
        sys.exit()