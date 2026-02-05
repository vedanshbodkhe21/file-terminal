# File-Based Terminal Emulator

A simple terminal emulator that reads commands from a text file and appends the output to it.

## How to use

1. Run the emulator script:
   ```bash
   python3 emulator.py
   ```
2. Open `terminal.txt`.
3. Type a command after the `$ ` prompt, for example:
   ```
   $ ls
   ```
4. Save the file.
5. The emulator will detect the change, execute the command, and update `terminal.txt`.

## Files
- `emulator.py`: The logic that watches the file and runs commands.
- `terminal.txt`: The "interface" where you type commands and see output.
