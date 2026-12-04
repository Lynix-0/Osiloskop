import tkinter as tk
from tkinter import ttk,messagebox
import numpy as np
import signal_generator
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg



root= tk.Tk()

root.title("Virtual Oscilloscope")
root.geometry("1200x760")
root.configure(bg ="#1E1E1E")

title = tk.Label(root, 
                text = "Virtual Oscilloscope",
                font= ("Arial",24,"bold"),
                fg="white",
                bg="#1E1E1E"
                )
title.pack(pady=20)
generator_frame = tk.LabelFrame(
    root,
    text= 'Signal Generator',
    font=("Arial", 14, "bold"),
    fg="yellow",
    bg="#252525",
    padx=20,
    pady=20
)
generator_frame.pack(side="left",padx=20,pady=20,fill="y")
frequency_label = tk.Label(
    generator_frame,
    text ="Frequency (Hz)",
    fg="white",
    bg = "#1E1E1E"
)

frequency_label.grid(row=0,column=0,padx=0,pady=0)

frequency_entry = tk.Entry(generator_frame,width=20)
frequency_entry.grid(row=0,column=1,padx=10,pady=10)
frequency_entry.insert(0,"50")

amplitude_label = tk.Label(
    generator_frame,
    text ="Amplitude (V)",
    fg ="red",
    background= "#1E1E1E"
)
amplitude_label.grid(row=1,column=0,padx=10,pady=10)
amplitude_entry= tk.Entry(generator_frame,width=20)
amplitude_entry.grid(row=1,column=1,padx=10,pady=10)
amplitude_entry.insert(0,"5")
phase_label = tk.Label(
    generator_frame, 
    text= "Phase (°)",
    fg="white",
    bg="#252525"
)
phase_label.grid(row=2,column=0,padx=10,pady=10)
phase_entry= tk.Entry(generator_frame,width=20)
phase_entry.grid(row=2,column=1,padx=10,pady=10)
phase_entry.insert(0, "0")

offset_label= tk.Label(generator_frame,text="DC Offset (V)",fg="white",bg="#252525")
offset_label.grid(row=3,column=0,padx=10,pady=10)
offset_entry= tk.Entry(generator_frame,width=20)
offset_entry.grid(row=3,column=1,padx=10,pady=10)
offset_entry.insert(0,"0")


wave_label= tk.Label(
    generator_frame,
    text = "Wave type",
    fg = "white",
    bg = "#1E1E1E"
)

wave_label.grid(row=4,column=0,padx=10,pady=10)
wave_box = ttk.Combobox(
    generator_frame,
    values = ["Sine","Square", "Triangle"],
    state = "readonly",
    width= 20
)
wave_box.grid(row=4,column=1,padx=10,pady=10)
wave_box.current(0)




def generate_signal():
    try:
        frequency = float(frequency_entry.get())
        print("Selected Frequency:", frequency)
        amplitude = float(amplitude_entry.get())
        wave_type = wave_box.get().lower()
        phase = float(phase_entry.get())
        offset = float(offset_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input","Please enter numerical values!")
    if frequency<=0:
        messagebox.showerror("Invalid Frequency","Frequency must be greater than zero!")
        return
    if amplitude<0:
        messagebox.showerror("Invalid Amplitude","Amplitude cannot be negative!")
        return

    t = np.linspace(0, 0.1, 1000, endpoint=False)

    signal = signal_generator.generate_signal(
        wave_type, t, amplitude, frequency, phase, offset
    )
    print("Generated Frequency:", signal["frekans"])
    ax.clear()
    ax.plot(signal["zaman"],signal["y_verisi"])
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Voltage (V)")
    ax.set_title("Generated Signal")
    ax.grid(True)
    canvas.draw()
    print("Wave Type:", signal["tur"])
    print("Frequency:", signal["frekans"])
    print("Amplitude:", signal["genlik"])

    print("Time:", signal["zaman"][:5])
    print("Voltage:", signal["y_verisi"][:5])



generate_button = tk.Button(
    generator_frame,
    text= "Generate signal",
    font=("Arial",12),
    bg="green",
    fg = "white",
    command=generate_signal
    
)

generate_button.grid(row=5,column=0,columnspan=2,pady=20)

display_frame = tk.LabelFrame(root,text="Oscilloscope Display",font=("Arial",14,"bold"),fg="white",bg="#252525",padx=10,pady=10)
display_frame.pack(side="left",fill="both",expand=True,padx=20,pady=20)
fig = Figure(figsize=(7,5),dpi=100)
ax= fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig,master=display_frame)
canvas.get_tk_widget().pack(fill="both",expand=True)
canvas.draw()
root.mainloop()