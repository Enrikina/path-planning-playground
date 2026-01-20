import pygame
import pygame_gui
import sys
from state import State

import numpy as np

from typing import Tuple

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

        # TODO: Menu mode UI.
        self.start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((350, 350), (100, 50)),
            text='Go To Draw Mode.',
            manager=self.ui_manager
        )

        # Labels
        self.num_rows_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((250, 200), (100, 30)),
            text="Number of Rows:",
            manager=self.ui_manager
        )
        self.num_cols_label = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((250, 250), (100, 30)),
            text="Number of Cols:",
            manager=self.ui_manager
        )

        # Inputs
        self.num_rows = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((360, 200), (200, 30)),
            manager=self.ui_manager
        )
        self.num_cols = pygame_gui.elements.UITextEntryLine(
            relative_rect=pygame.Rect((360, 250), (200, 30)),
            manager=self.ui_manager
        )

        # TODO: Draw mode UI.

        
        # Planning parameters
        self.start_point: Tuple[int, int] = (0, 0)
        self.end_point: Tuple[int, int] = (0, 0)
        self.grid: np.ndarray = np.zeros((1,1))

        # TODO: Planning mode viz parameters

        self.setup()

    def setup(self):
        pygame.display.set_caption("Path Planning Playground")
        self.run_loop()

    def from_menu_to_map(self) -> None:
        print("Switching to DRAW Mode!")
        print(f"Input 1: {self.num_rows.get_text()}")
        print(f"Input 2: {self.num_cols.get_text()}")

        if not self.num_rows.get_text().isnumeric() or not self.num_cols.get_text().isnumeric():
            print('Invalid row/col count input.')
            return
        
        self.state = State.MAP
        self.grid = np.zeros((int(self.num_rows.get_text()), int(self.num_cols.get_text())))

        # Hide Menu UI
        self.start_button.hide()
        self.num_rows_label.hide()
        self.num_cols_label.hide()
        self.num_rows.hide()
        self.num_cols.hide()

        # Show Map Mode UI 

    def draw_grid(self) -> None:
        # Viz parameters
        rows, cols = self.grid.shape
        # Simply use the full screen for now, maybe add margins later
        cell_w = self.window_size[0] / cols
        cell_h = self.window_size[1] / rows

        for r in range(rows):
            for c in range(cols):
                # rect: (left, top, width, height)
                rect = pygame.Rect(c * cell_w, r * cell_h, cell_w, cell_h)
                
                # Draw cell background (white for empty)
                pygame.draw.rect(self.screen, (255, 255, 255), rect)
                # Draw cell border (black)
                pygame.draw.rect(self.screen, (0, 0, 0), rect, 1)
        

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
                    pass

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
                # Draw simulation
                pass
            
            # Simple debug circle to prove we are rendering
            # pygame.draw.circle(self.screen, (255, 255, 255), (10, 10), 5)

            pygame.display.flip()
            
        # Clean up
        pygame.quit()
        sys.exit()