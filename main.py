import tkinter as tk
from tkinter import ttk,messagebox
import numpy as np
import signal_generator
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root= tk.Tk()
root.title("Virtual Oscilloscope")
root.geometry("1200x900")
root.configure(bg ="#1E1E1E")
title = tk.Label(root,text = "Virtual Oscilloscope",font= ("Arial",24,"bold"),
fg="white",bg="#1E1E1E")
title.pack(pady=20)
channels_frame = tk.LabelFrame(root,bg="#1E1E1E")#kanalların penceresinin açılması
channels_frame.pack(side="left",padx=10,pady=20,fill="y")
channel1_frame = tk.LabelFrame(channels_frame,text= 'Channel 1 (CH1)',font=("Arial", 14, "bold"),fg="yellow",bg="#252525",padx=20,pady=20)#birinci kanal yapısının kurulması için içine frekans,genlik,faz açısı,offset,dalga türü çeşitlerinin eklenmesi sağlanmıştır.
channel1_frame.pack(side="top",padx=10,pady=10,fill="x")
frequency_label_ch1 = tk.Label(channel1_frame,text ="Frequency (Hz)",fg="white",bg = "#1E1E1E")
frequency_label_ch1.grid(row=0,column=0,padx=0,pady=0)
frequency_entry_ch1 = tk.Entry(channel1_frame,width=20)
frequency_entry_ch1.grid(row=0,column=1,padx=10,pady=10)
frequency_entry_ch1.insert(0,"50")
amplitude_label_ch1 = tk.Label(channel1_frame,text ="Amplitude (V)",fg ="red",bg= "#1E1E1E")
amplitude_label_ch1.grid(row=1,column=0,padx=10,pady=10)
amplitude_entry_ch1= tk.Entry(channel1_frame,width=20)
amplitude_entry_ch1.grid(row=1,column=1,padx=10,pady=10)
amplitude_entry_ch1.insert(0,"5")
phase_label_ch1 = tk.Label(channel1_frame, text= "Phase (°)",fg="white",bg="#252525")
phase_label_ch1.grid(row=2,column=0,padx=10,pady=10)
phase_entry_ch1= tk.Entry(channel1_frame,width=20)
phase_entry_ch1.grid(row=2,column=1,padx=10,pady=10)
phase_entry_ch1.insert(0, "0")
offset_label_ch1= tk.Label(channel1_frame,text="DC Offset (V)",fg="white",bg="#252525")
offset_label_ch1.grid(row=3,column=0,padx=10,pady=10)
offset_entry_ch1= tk.Entry(channel1_frame,width=20)
offset_entry_ch1.grid(row=3,column=1,padx=10,pady=10)
offset_entry_ch1.insert(0,"0")
wave_label_ch1= tk.Label(channel1_frame,text = "Wave type",fg = "white",bg = "#1E1E1E")
wave_label_ch1.grid(row=4,column=0,padx=10,pady=10)
wave_box_ch1 = ttk.Combobox(channel1_frame,values = ["Sine","Square", "Triangle"],state = "readonly",width= 20)
wave_box_ch1.grid(row=4,column=1,padx=10,pady=10)
wave_box_ch1.current(0)
ch1_enabled = tk.BooleanVar(value=True)
ch1_checkbox = tk.Checkbutton(channel1_frame, text="CH1 Enabled",variable= ch1_enabled,fg="yellow",bg="#252525",selectcolor="#252525",activebackground="#252525",activeforeground="yellow")
ch1_checkbox.grid(row=5,column=0,columnspan=2,pady=5)

channel2_frame = tk.LabelFrame(channels_frame,text="Channel 2 (CH2)",font=("Arial",14,"bold"),fg="cyan",bg="#252525",padx=20,pady=20)#ikinci kanal yapısının kurulması için içine frekans,genlik,faz açısı,offset,dalga türü çeşitlerinin eklenmesi sağlanmıştır.
channel2_frame.pack(side="top",padx=10,pady=10, fill="x")
frequency_label_ch2 = tk.Label(channel2_frame,text="Frequency (Hz)",fg="white",bg="#252525")
frequency_label_ch2.grid(row=0,column=0,padx=10,pady=10)
frequency_entry_ch2=tk.Entry(channel2_frame,width=20)
frequency_entry_ch2.grid(row=0,column=1,padx=10,pady=10)
frequency_entry_ch2.insert(0,"100")
amplitude_label_ch2 = tk.Label(channel2_frame,text="Amplitude (V)",fg="red",bg="#252525")
amplitude_label_ch2.grid(row=1,column=0,padx=10,pady=10)
amplitude_entry_ch2= tk.Entry(channel2_frame,width=20)
amplitude_entry_ch2.grid(row=1,column=1,padx=10,pady=10)
amplitude_entry_ch2.insert(0,"3")
phase_label_ch2 = tk.Label(channel2_frame,text="Phase (°)",fg="white",bg="#252525")
phase_label_ch2.grid(row=2,column=0,padx=10,pady=10)
phase_entry_ch2 = tk.Entry(channel2_frame,width=20)
phase_entry_ch2.grid(row=2,column=1,padx=10,pady=10)
phase_entry_ch2.insert(0,"90")
offset_label_ch2 = tk.Label(channel2_frame,text="DC Offset (V)",fg="white",bg="#252525")
offset_label_ch2.grid(row=3,column=0,padx=10,pady=10)
offset_entry_ch2= tk.Entry(channel2_frame,width=20)
offset_entry_ch2.grid(row=3,column=1,padx=10,pady=10)
offset_entry_ch2.insert(0,"0")
wave_label_ch2= tk.Label(channel2_frame,text = "Wave type",fg = "white",bg = "#1E1E1E")
wave_label_ch2.grid(row=4,column=0,padx=10,pady=10)
wave_box_ch2 = ttk.Combobox(channel2_frame,values = ["Sine","Square", "Triangle"],state = "readonly",width= 20)
wave_box_ch2.grid(row=4,column=1,padx=10,pady=10)
wave_box_ch2.current(0)
ch2_enabled = tk.BooleanVar(value=True)
ch2_checkbox = tk.Checkbutton(channel2_frame, text="CH2 Enabled",variable= ch2_enabled,fg="yellow",bg="#252525",selectcolor="#252525",activebackground="#252525",activeforeground="yellow")
ch2_checkbox.grid(row=5,column=0,columnspan=2,pady=5)

def generate_signal():
    try:
        frequency_ch1 = float(frequency_entry_ch1.get())
        print("Selected Frequency:", frequency_ch1)
        amplitude_ch1 = float(amplitude_entry_ch1.get())
        wave_type_ch1 = wave_box_ch1.get().lower()
        phase_ch1 = float(phase_entry_ch1.get())
        offset_ch1 = float(offset_entry_ch1.get())
    except ValueError:
        messagebox.showerror("Invalid Input","Please enter numerical values!")
        return
    if frequency_ch1<=0:
        messagebox.showerror("Invalid Frequency","Frequency must be greater than zero!")
        return
    if amplitude_ch1<0:
        messagebox.showerror("Invalid Amplitude","Amplitude cannot be negative!")
        return

    t = np.linspace(0, 0.1, 1000, endpoint=False)

    signal = signal_generator.generate_signal(wave_type_ch1, t, amplitude_ch1, frequency_ch1, phase_ch1, offset_ch1)
    print("Generated Frequency:", signal["frekans"])
    ax.clear()
    if not ch1_enabled.get() and not ch2_enabled.get():
        ax.clear()
        configure_graph()
        ax.set_xlim(0,0.1)
        ax.set_ylim(-5,5)
        ax.grid(True)
        ax.text(0.5,0.5,"NO ACTIVE CHANNELS",transform=ax.transAxes,ha="center",va="center",fontsize=14,color="gray")
        canvas.draw()
        return
    if ch1_enabled.get():
        ax.plot(signal["zaman"],signal["y_verisi"],color="gold",label="CH1")
        configure_graph()
        canvas.draw()
        print("Wave Type:", signal["tur"])
        print("Frequency:", signal["frekans"])
        print("Amplitude:", signal["genlik"])
        print("Time:", signal["zaman"][:5])
        print("Voltage:", signal["y_verisi"][:5]) 
    if ch2_enabled.get():

        try:
            frequency_ch2 = float(frequency_entry_ch2.get())
            amplitude_ch2 = float(amplitude_entry_ch2.get())
            phase_ch2 = float(phase_entry_ch2.get())
            offset_ch2 = float(offset_entry_ch2.get())

            wave_type_ch2 = wave_box_ch2.get().lower()

        except ValueError:
            messagebox.showerror(
            "Invalid Input",
            "Please enter valid CH2 values!")
            return
        if frequency_ch2<=0:
            messagebox.showerror("Invalid Frequency","Frequency must be greater than zero!")
            return
        if amplitude_ch2<0:
            messagebox.showerror("Invalid Amplitude","Amplitude cannot be negative!")
            return
        signal_ch2 = signal_generator.generate_signal(wave_type_ch2,t,amplitude_ch2,frequency_ch2,phase_ch2,offset_ch2)
        print("CH2 Frequency:", signal_ch2["frekans"])
        print("CH2 Wave Type:",signal_ch2["tur"])
        ax.plot(signal_ch2["zaman"],signal_ch2["y_verisi"],color="deepskyblue",label="CH2")
        configure_graph()
        ax.legend()
        canvas.draw()

generate_button = tk.Button(channel1_frame,text= "Generate signal",font=("Arial",12),bg="green",fg = "white",command=generate_signal)
generate_button.grid(row=6,column=0,columnspan=2,pady=20)
display_frame = tk.LabelFrame(root,text="Oscilloscope Display",font=("Arial",14,"bold"),fg="white",bg="#252525",padx=10,pady=10)
display_frame.pack(side="left",fill="both",expand=True,padx=20,pady=20)
fig = Figure(figsize=(7,5),dpi=100)
ax= fig.add_subplot(111)
def configure_graph():
    ax.set_title("Oscilloscope Display")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Voltage (V)")
    ax.grid(True)
configure_graph()
ax.text(0.5,0.5,"PRESS GENERATE SIGNAL TO START",transform=ax.transAxes,ha="center",va="center",fontsize=14,color="gray")
canvas = FigureCanvasTkAgg(fig,master=display_frame)
canvas.get_tk_widget().pack(fill="both",expand=True)
canvas.draw()
root.mainloop()