import tkinter as tk
from tkinter import ttk,messagebox
import numpy as np
import signal_generator
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def format_voltage(value):
    if value < 1:
        return f"{value * 1000:g} mV"
    else:
        return f"{value:g} V"
def format_time(value):
    if value >= 1:
        return f"{value:g} s"

    elif value >= 0.001:
        return f"{value * 1000:g} ms"

    else:
        return f"{value * 1000000:g} µs"
def calculate_sample_count(total_time, max_frequency):

    sample_count = int(np.ceil(20 * max_frequency * total_time))

    return max(2000, sample_count)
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
volt_div_values = [0.001, 0.002, 0.005,0.01,0.02,0.05,0.1,0.2,0.5,1,2,5,10,20]
volt_div_index_ch1 = tk.IntVar(value=10)
volt_div_label_ch1 = tk.Label(channel1_frame,text="Volt/Div",fg="white",bg="#252525")
volt_div_label_ch1.grid(row=6,column=0,padx=10,pady=10)
volt_div_frame_ch1 = tk.Frame(channel1_frame,bg="#252525")
volt_div_frame_ch1.grid(row=6,column=1,padx=10,pady=10)
def decrease_volt_div_ch1():
    if volt_div_index_ch1.get()>0:
        old_value = volt_div_values[volt_div_index_ch1.get()]
        volt_div_index_ch1.set(volt_div_index_ch1.get()-1)
        update_volt_div_ch1(old_value)
def increase_volt_div_ch1():
    if volt_div_index_ch1.get()< len(volt_div_values)-1:
        old_value = volt_div_values[volt_div_index_ch1.get()]
        volt_div_index_ch1.set(volt_div_index_ch1.get()+1)
        update_volt_div_ch1(old_value)
def update_volt_div_ch1(old_value):
    new_value = volt_div_values[volt_div_index_ch1.get()]
    volt_div_value_label_ch1.config(text=format_voltage(new_value))
    for line in ax.lines:
        if line.get_label()== "CH1":
            old_y = line.get_ydata()
            new_y = old_y * old_value / new_value
            line.set_ydata(new_y)
    canvas.draw_idle()
volt_minus_ch1  = tk.Button(volt_div_frame_ch1,text="-",width=3,command=decrease_volt_div_ch1)
volt_minus_ch1.pack(side="left",padx=3)
volt_div_value_label_ch1= tk.Label(volt_div_frame_ch1,text="2 V",fg="yellow",bg="#252525")
volt_div_value_label_ch1.pack(side="left",padx=5)
volt_plus_ch1 = tk.Button(volt_div_frame_ch1,text="+",width=3,command=increase_volt_div_ch1)
volt_plus_ch1.pack(side="left",padx=3)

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
volt_div_index_ch2 = tk.IntVar(value=10)
volt_div_label_ch2 = tk.Label(channel2_frame,text="Volt/Div",fg="white",bg="#252525")
volt_div_label_ch2.grid(row=6,column=0,padx=10,pady=10)
volt_div_frame_ch2 = tk.Frame(channel2_frame,bg="#252525")
volt_div_frame_ch2.grid(row=6,column=1,padx=10,pady=10)
def decrease_volt_div_ch2():
    if volt_div_index_ch2.get()>0:
            old_value = volt_div_values[volt_div_index_ch2.get()]
            volt_div_index_ch2.set(volt_div_index_ch2.get()-1)
            update_volt_div_ch2(old_value)
def increase_volt_div_ch2():
    if volt_div_index_ch2.get()< len(volt_div_values)-1:
        old_value = volt_div_values[volt_div_index_ch2.get()]
        volt_div_index_ch2.set(volt_div_index_ch2.get()+1)
        update_volt_div_ch2(old_value)
def update_volt_div_ch2(old_value):
    new_value = volt_div_values[volt_div_index_ch2.get()]
    volt_div_value_label_ch2.config(text=format_voltage(new_value))
    for line in ax.lines:
        if line.get_label()== "CH2":
            old_y = line.get_ydata()
            new_y = old_y * old_value / new_value
            line.set_ydata(new_y)
    canvas.draw_idle()
volt_minus_ch2  = tk.Button(volt_div_frame_ch2,text="-",width=3,command=decrease_volt_div_ch2)
volt_minus_ch2.pack(side="left",padx=3)
volt_div_value_label_ch2= tk.Label(volt_div_frame_ch2,text="2 V",fg="yellow",bg="#252525")
volt_div_value_label_ch2.pack(side="left",padx=5)
volt_plus_ch2 = tk.Button(volt_div_frame_ch2,text="+",width=3,command=increase_volt_div_ch2)
volt_plus_ch2.pack(side="left",padx=3)
stored_settings = {}
def generate_signal():#grafik üreitimi sağlanmasını sağlayan fonksiyon
    time_div = time_div_values[time_div_index.get()]
    total_time = 10* time_div
    stored_settings.clear()
    ax.clear()
    if not ch1_enabled.get() and not ch2_enabled.get():#eğer ki uygulamada iki kanal da seçilmemişse grafik ekranında kanal ekli değil yazısının çıkmasını sağlayan if komutu
        ax.clear()
        configure_graph()
        ax.set_xlim(0,total_time)
        ax.set_ylim(-5,5)
        ax.grid(True)
        ax.text(0.5,0.5,"NO ACTIVE CHANNELS",transform=ax.transAxes,ha="center",va="center",fontsize=14,color="gray")
        canvas.draw()
        return
    if ch1_enabled.get():#kanal 1 aktif iken grafik çizimi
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
        sample_count_ch1 = calculate_sample_count(total_time,frequency_ch1)
        t_ch1 = np.linspace(0,total_time,sample_count_ch1,endpoint=False)
        signal = signal_generator.generate_signal(wave_type_ch1, t_ch1, amplitude_ch1, frequency_ch1, phase_ch1, offset_ch1)
        stored_settings["CH1"] = (wave_type_ch1,amplitude_ch1,frequency_ch1,phase_ch1,offset_ch1)
        print("Generated Frequency:", signal["frekans"])
        volt_div_ch1 = volt_div_values[volt_div_index_ch1.get()]
        ax.plot(signal["zaman"],signal["y_verisi"]/volt_div_ch1,color="gold",label="CH1")
        print("Wave Type:", signal["tur"])
        print("Frequency:", signal["frekans"])
        print("Amplitude:", signal["genlik"])
        print("Time:", signal["zaman"][:5])
        print("Voltage:", signal["y_verisi"][:5]) 
    if ch2_enabled.get():#kanal 2 aktif iken graifk çizimi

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
        sample_count_ch2 = calculate_sample_count(total_time,frequency_ch2)
        t_ch2 = np.linspace(0,total_time,sample_count_ch2,endpoint=False)
        signal_ch2 = signal_generator.generate_signal(wave_type_ch2,t_ch2,amplitude_ch2,frequency_ch2,phase_ch2,offset_ch2)
        stored_settings["CH2"] = (wave_type_ch2,amplitude_ch2,frequency_ch2,phase_ch2,offset_ch2)
        print("CH2 Frequency:", signal_ch2["frekans"])
        print("CH2 Wave Type:",signal_ch2["tur"])
        volt_div_ch2 = volt_div_values[volt_div_index_ch2.get()]
        ax.plot(signal_ch2["zaman"],signal_ch2["y_verisi"]/volt_div_ch2,color="deepskyblue",label="CH2")
    configure_graph()
    ax.set_xlim(0,total_time)
    if len(ax.lines)>0:
        ax.legend(loc="lower right")

    canvas.draw()
    print(stored_settings)

generate_button = tk.Button(channels_frame,text= "Generate signal",font=("Arial",12),bg="green",fg = "white",command=generate_signal)# sinyal oluşturma butonunu ekleyen kod dizisi
generate_button.pack(side="top",before=channel2_frame,pady=10)
display_frame = tk.LabelFrame(root,text="Oscilloscope Display",font=("Arial",14,"bold"),fg="white",bg="#252525",padx=10,pady=10)
display_frame.pack(side="left",fill="both",expand=True,padx=20,pady=20)
time_frame = tk.Frame(display_frame, bg="#252525")
time_frame.pack(side="top",pady=10)
time_label = tk.Label(time_frame,text="Time/Div (s)",fg="white",bg="#252525")
time_label.pack(side="left",padx=5)
time_div_values =[0.00001, 0.00002, 0.00005,0.0001, 0.0002, 0.0005,0.001,0.002,0.005,0.01,0.02,0.05,0.1]
time_div_index = tk.IntVar(value=9)
def decrease_time_div():
    if time_div_index.get()>0:
        time_div_index.set(time_div_index.get()-1)
        update_time_div_label()
def increase_time_div():
    if time_div_index.get()<len(time_div_values)-1:
        time_div_index.set(time_div_index.get()+1)
        update_time_div_label()
def update_time_div_label():
    value= time_div_values[time_div_index.get()]
    time_value_label.config(text=format_time(value))
    total_time = 10 * value
    for line in ax.lines:
        channel = line.get_label()
        if channel in stored_settings:
            wave_type, amplitude, frequency, phase, offset = stored_settings[channel]
            sample_count = calculate_sample_count(total_time, frequency)
            print(f"{channel}: Frequency = {frequency} Hz, Samples = {sample_count}")
            t = np.linspace(0, total_time, sample_count, endpoint=False)
            signal = signal_generator.generate_signal(wave_type, t, amplitude, frequency, phase, offset)
        if channel == "CH1":
            volt_div = volt_div_values[volt_div_index_ch1.get()]
        elif channel == "CH2":
            volt_div = volt_div_values[volt_div_index_ch2.get()]
        line.set_xdata(t)
        line.set_ydata(signal["y_verisi"] / volt_div)
    ax.set_xlim(0,total_time)
    ax.set_xticks(np.linspace(0,total_time,11))
    canvas.draw_idle()
time_minus_button=tk.Button(time_frame,text="-",width=3,command=decrease_time_div)
time_minus_button.pack(side="left",padx=5)
time_value_label= tk.Label(time_frame,text="10 ms",fg="white",bg="#252525",font=("Arial",12,"bold"))
time_value_label.pack(side="left",padx=5)
time_plus_button = tk.Button(time_frame,text="+",width=3,command=increase_time_div)
time_plus_button.pack(side="left",padx=5)
fig = Figure(figsize=(7,5),dpi=100)
ax= fig.add_subplot(111)    
def configure_graph():#grafiklerin etrafına yazılan yazıların fonksiyonu
    ax.set_title("Oscilloscope Display")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Vertical Position (div)")
    ax.set_ylim(-4,4)
    ax.set_yticks(np.arange(-4,5,1))
    ax.grid(True)
configure_graph()
ax.text(0.5,0.5,"PRESS GENERATE SIGNAL TO START",transform=ax.transAxes,ha="center",va="center",fontsize=14,color="gray")
canvas = FigureCanvasTkAgg(fig,master=display_frame)
canvas.get_tk_widget().pack(fill="both",expand=True)
canvas.draw()
root.mainloop()