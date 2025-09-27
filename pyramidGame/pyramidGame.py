import tkinter as tk

def generate_pattern():
    output_text.delete(1.0, tk.END)  # Clear previous output
    try:
        n = int(height_entry.get())  # Get the height input
        if n <= 0:
            output_text.insert(tk.END, "Enter a positive integer.")
            return
    except ValueError:
        output_text.insert(tk.END, "Enter a valid integer.")
        return

    # Build the pyramid pattern line by line using loops
    pattern_lines = []
    for i in range(1, n + 1):
        # Create spaces for pyramid alignment
        spaces = ' ' * (n - i)
        # Create ascending numbers from 1 to i
        numbers = ''.join(str(x) for x in range(1, i + 1))
        # Combine and append pattern line
        pattern_lines.append(spaces + numbers)

    # Display the pattern in the text widget
    output_text.insert(tk.END, '\n'.join(pattern_lines))

root = tk.Tk()
root.title("Number Pyramid Pattern Generator")
root.geometry("400x400")

tk.Label(root, text="Enter Pyramid Height:", font=("Arial", 14)).pack(pady=10)
height_entry = tk.Entry(root, font=("Arial", 14), justify='center')
height_entry.pack(pady=5)

generate_button = tk.Button(root, text="Generate Pattern", font=("Arial", 12), command=generate_pattern)
generate_button.pack(pady=10)

output_text = tk.Text(root, height=15, font=("Courier New", 14))
output_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(root, command=output_text.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
output_text.config(yscrollcommand=scrollbar.set)

root.mainloop()
