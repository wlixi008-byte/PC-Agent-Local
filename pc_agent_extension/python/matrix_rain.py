import shutil
import random
import time
import sys
import ctypes

# WinAPI constants for colors
STD_OUTPUT_HANDLE = -11
FOREGROUND_GREEN = 0x0002
FOREGROUND_INTENSITY = 0x0008

def enable_virtual_terminal_processing():
    # Enable ANSI escape sequences on Windows
    kernel32 = ctypes.windll.kernel32
    hOut = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
    out_mode = ctypes.c_ulong()
    kernel32.GetConsoleMode(hOut, ctypes.byref(out_mode))
    ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
    new_mode = out_mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
    kernel32.SetConsoleMode(hOut, new_mode)

def matrix_rain():
    enable_virtual_terminal_processing()
    
    # Get terminal size
    cols, rows = shutil.get_terminal_size()
    
    # Initialize drops
    drops = [0] * cols
    
    # Matrix characters
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()_+"
    
    print("\033[2J") # Clear screen
    
    try:
        while True:
            # Move cursor to top left
            print("\033[H", end="")
            
            output = ""
            for i in range(cols):
                if drops[i] > 0:
                    # Print a character at the current drop position
                    # Random char
                    char = random.choice(chars)
                    
                    # ANSI Color: Bright Green
                    # Move cursor to (row, col)
                    # Note: ANSI escape is row, col (1-based)
                    
                    if drops[i] <= rows:
                        print(f"\033[{drops[i]};{i+1}H\033[1;32m{char}\033[0m", end="")
                        
                        # Sometimes turn the head white/bright
                        if random.random() > 0.9:
                             print(f"\033[{drops[i]};{i+1}H\033[1;37m{char}\033[0m", end="")

                    # Erase the tail (creates the falling effect length)
                    trail_length = 10
                    if drops[i] > trail_length:
                        erase_row = drops[i] - trail_length
                        if erase_row <= rows:
                             print(f"\033[{erase_row};{i+1}H ", end="")

                # Update drop position
                if drops[i] > 0:
                    drops[i] += 1
                    if drops[i] > rows + 15: # Let it fall off screen a bit
                        drops[i] = 0
                elif random.random() > 0.95: # Random start
                    drops[i] = 1
            
            sys.stdout.flush()
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\033[2J\033[H") # Clear on exit
        print("Matrix disconnected.")

if __name__ == "__main__":
    matrix_rain()
