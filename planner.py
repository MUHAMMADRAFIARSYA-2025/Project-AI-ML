import os
import time

def clear_screen():
    # Clears terminal for a clean UI experience
    os.system('cls' if os.name == 'nt' else 'clear')

def show_header():
    print("╔" + "═" * 42 + "╗")
    print("║          ✨ TASKMASTER PRO v1.0 ✨          ║")
    print("╠" + "═" * 42 + "╣")
    print(f"║ Date: {time.strftime('%Y-%m-%d')}      | Status: Operational ║")
    print("╚" + "═" * 42 + "╝")

def main():
    tasks = []
    
    while True:
        clear_screen()
        show_header()
        
        # Task Display Section
        print("\n  CURRENT TASKS:")
        print("  " + "─" * 20)
        
        if not tasks:
            print("  [!] Your inbox is empty. Time to relax!")
        else:
            for i, task in enumerate(tasks, 1):
                status_icon = "✔" if task['done'] else "○"
                # Striking through completed tasks visually
                display_name = f"\033[90m{task['name']} (Completed)\033[0m" if task['done'] else task['name']
                print(f"  {i}. [{status_icon}] {display_name}")
        
        # Navigation Menu
        print("\n" + "═" * 44)
        print(" [N] New Task | [D] Delete | [C] Complete | [Q] Quit")
        print("═" * 44)
        
        choice = input("\n» Select an action: ").strip().lower()

        if choice == 'n':
            name = input("  ➕ Enter task description: ").strip()
            if name:
                tasks.append({'name': name, 'done': False})
        
        elif choice == 'd':
            try:
                val = int(input("  🗑️ Enter task number to remove: "))
                tasks.pop(val - 1)
            except (ValueError, IndexError):
                print("  ⚠️ Error: Invalid task number.")
                time.sleep(1.2)
        
        elif choice == 'c':
            try:
                val = int(input("  ✅ Enter task number to complete: "))
                tasks[val - 1]['done'] = True
            except (ValueError, IndexError):
                print("  ⚠️ Error: Invalid task number.")
                time.sleep(1.2)
        
        elif choice == 'q':
            print("\n  Exiting... Stay productive! 👋")
            break
        
        else:
            print("  ⚠️ Command not recognized.")
            time.sleep(1)

if __name__ == "__main__":
    main()