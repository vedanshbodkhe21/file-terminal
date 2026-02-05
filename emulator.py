import os
import subprocess
import time

TERMINAL_FILE = "terminal.txt"
PROMPT = "$ "

def run_command(command):
    try:
        # Run command and capture output
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=30
        )
        return result.stdout + result.stderr
    except Exception as e:
        return str(e)

def main():
    if not os.path.exists(TERMINAL_FILE):
        with open(TERMINAL_FILE, "w") as f:
            f.write(PROMPT)
    
    print(f"Watching {TERMINAL_FILE}...")
    
    with open(TERMINAL_FILE, "r") as f:
        last_content = f.read()
    
    last_mtime = os.path.getmtime(TERMINAL_FILE)
    
    while True:
        try:
            current_mtime = os.path.getmtime(TERMINAL_FILE)
            if current_mtime > last_mtime:
                # Update mtime immediately so we don't double-process if we're slow
                last_mtime = current_mtime
                
                with open(TERMINAL_FILE, "r") as f:
                    content = f.read()
                
                # Check if the user added something after the last prompt
                last_prompt_idx = content.rfind(PROMPT)
                if last_prompt_idx != -1:
                    command = content[last_prompt_idx + len(PROMPT):].strip()
                    
                    if command:
                        print(f"Executing: {command}")
                        # In case the user typed multiple lines, we only take the first line as command? 
                        # Or just the whole thing? Usually shell commands can be multi-line but let's stick to one.
                        # Actually, let's take the first non-empty line after the prompt.
                        command_lines = command.split('\n')
                        actual_command = command_lines[0].strip()
                        
                        if actual_command:
                            output = run_command(actual_command)
                            print(output)
                            with open(TERMINAL_FILE, "a") as f:
                                f.write("\n")
                                if output:
                                    if not output.endswith("\n"):
                                        output += "\n"
                                    f.write(output)
                                f.write(PROMPT)
                            
                            # Sync content and mtime after our write
                            with open(TERMINAL_FILE, "r") as f:
                                last_content = f.read()
                                print("{}".format(last_content))
                            last_mtime = os.path.getmtime(TERMINAL_FILE)
                        else:
                            last_content = content
                    else:
                        last_content = content
                else:
                    last_content = content
            
            time.sleep(0.5)
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    main()
