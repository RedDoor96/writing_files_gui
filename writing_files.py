import tkinter as tk

root = tk.Tk()
root.geometry('800x500')
root.title('writing to file gui')

user_input = tk.StringVar()
last_input = tk.StringVar()
file_input = tk.StringVar()

def write_file():
    file = open(file_input.get(), 'a')

    file.write(f'{user_input.get()}\n')
    last_input.set(user_input.get())

    file.close()
    return

last_text = tk.Label(root, textvariable=last_input)
input_frame = tk.Frame(root)
entry_input = tk.Entry(input_frame, textvariable= user_input)
gui_to_file = tk.Button(input_frame, text='append', command= write_file)
file_select = tk.Entry(root, textvariable=file_input)

last_text.pack()
input_frame.pack()
entry_input.pack(side = 'left')
gui_to_file.pack(side = 'right', padx= 5)
file_select.pack()


tk.mainloop()
