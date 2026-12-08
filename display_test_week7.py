"""7. hafta: PNG ekran kaydi ve CSV veri aktarimi.

6. haftanin Zaman/XY, trigger, imlec, Position ve AUTO V/div
fonksiyonlari korunur. Yeni iki buton dosya kaydini baslatir.

CH1/CH2 Position: yalnizca Zaman modunun GORUNUMUNU kaydirir.
Olculen fiziksel gerilim ve trigger hesaplari degismez.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, CheckButtons, RadioButtons, Button

from oscilloscope_display import plot_channels, update_scales, update_channels
from cursor_measurement import CursorMeasurement
from trigger_control import TriggerController
from xy_mode import XYMode
from channel_position import ChannelPosition
from export_manager import ExportManager

# Onceki haftalarla ayni sinyaller (0.8 saniye, 16000 ornek).
time_values = np.linspace(0, 0.8, 16000, endpoint=False)
ch1 = 5 * np.sin(2 * np.pi * 50 * time_values)
ch2 = 3 * np.sin(2 * np.pi * 100 * time_values + np.pi / 4)

fig = plot_channels(time_values, ch1, ch2, volt_div=2.0, time_div=0.01)
fig.set_size_inches(14, 8.5)
fig.subplots_adjust(left=0.09, right=0.68, top=0.88, bottom=0.38)

# 5. hafta: Zaman / XY gorunumu.
ax_mode = fig.add_axes([0.73, 0.885, 0.24, 0.10])
ax_mode.set_facecolor("#152331")
view_selector = RadioButtons(ax_mode, ('Time', "XY"), active=0)
fig.text(0.73, 0.998, 'VIEW MODE', color="white", fontsize=10, va="top")

# 2. hafta: V/div, Time/div. 6. hafta: iki yeni konum kaydiricisi.
ax_volt = fig.add_axes([0.23, 0.30, 0.38, 0.028])
ax_time = fig.add_axes([0.23, 0.235, 0.38, 0.028])
ax_position1 = fig.add_axes([0.23, 0.17, 0.38, 0.028])
ax_position2 = fig.add_axes([0.23, 0.105, 0.38, 0.028])
volt_slider = Slider(ax_volt, "Volt/Div", 0.5, 5.0,
                     valinit=2.0, valstep=0.5, valfmt="%.1f V")
time_slider = Slider(ax_time, "Time/Div", 0.005, 0.02,
                     valinit=0.01, valstep=0.005, valfmt="%.3f s")
pos1_slider = Slider(ax_position1, "CH1 Position", -2.0, 2.0,
                     valinit=0.0, valstep=0.5, valfmt="%+.1f div")
pos2_slider = Slider(ax_position2, "CH2 Position", -2.0, 2.0,
                     valinit=0.0, valstep=0.5, valfmt="%+.1f div")
for slider_control in (volt_slider, time_slider, pos1_slider, pos2_slider):
    slider_control.label.set_color("white")
    slider_control.valtext.set_color("white")

# 6. hafta: Otomatik dikey olcek butonu.
ax_auto = fig.add_axes([0.30, 0.024, 0.23, 0.048])
auto_button = Button(ax_auto, "AUTO V/DIV",
                      color="#245A66", hovercolor="#357786")
auto_button.label.set_color("white")

# 7. hafta: Ekran fotografinin (PNG) ve sayisal verinin (CSV) kaydi.
ax_png = fig.add_axes([0.085, 0.024, 0.14, 0.048])
ax_csv = fig.add_axes([0.545, 0.024, 0.13, 0.048])
png_button = Button(ax_png, 'Save PNG',
                     color="#284B62", hovercolor="#39708D")
csv_button = Button(ax_csv, 'Save CSV',
                     color="#284B62", hovercolor="#39708D")
png_button.label.set_color("white")
csv_button.label.set_color("white")
save_message = fig.text(0.09, 0.081, 'Save: Ready',
                       color="#B8D7E6", fontsize=9, va="center")

# 2. hafta: CH1/CH2 gorunurlugu.
ax_channels = fig.add_axes([0.73, 0.76, 0.24, 0.12])
ax_channels.set_facecolor("#152331")
channels = CheckButtons(ax_channels, ["CH1", "CH2"], [True, True])
ax_channels.text(0.04, 0.96, 'Channels', transform=ax_channels.transAxes,
                 color="white", va="top", fontsize=9)

# 4. hafta: Trigger ayarlari.
ax_source = fig.add_axes([0.73, 0.62, 0.24, 0.12])
ax_source.set_facecolor("#152331")
source_selector = RadioButtons(ax_source, ("CH1", "CH2"), active=0)
ax_source.text(0.04, 0.96, 'Trigger Source', transform=ax_source.transAxes,
               color="white", va="top", fontsize=9)
ax_edge = fig.add_axes([0.73, 0.48, 0.24, 0.12])
ax_edge.set_facecolor("#152331")
edge_selector = RadioButtons(ax_edge, ('Rising', 'Falling'), active=0)
ax_edge.text(0.04, 0.96, 'Trigger Edge', transform=ax_edge.transAxes,
            color="white", va="top", fontsize=9)
ax_level = fig.add_axes([0.80, 0.425, 0.13, 0.025])
level_slider = Slider(ax_level, 'Threshold', -5.0, 5.0,
                       valinit=0.0, valstep=0.5, valfmt="%+.1f V")
level_slider.label.set_color("white")
level_slider.valtext.set_color("white")
ax_trigger_toggle = fig.add_axes([0.73, 0.35, 0.24, 0.06])
ax_trigger_toggle.set_facecolor("#152331")
trigger_toggle = CheckButtons(ax_trigger_toggle, ['Trigger Enabled'], [True])

# 3. hafta: Imlec kanal secimi ve bilgi paneli.
ax_active_measurement = fig.add_axes([0.73, 0.245, 0.24, 0.09])
ax_active_measurement.set_facecolor("#152331")
active_measurement = RadioButtons(ax_active_measurement, ("CH1", "CH2"), active=0)
ax_active_measurement.text(0.04, 0.96, 'Cursor Channel',
                     transform=ax_active_measurement.transAxes,
                     color="white", va="top", fontsize=9)
ax_info = fig.add_axes([0.73, 0.065, 0.24, 0.17])
ax_info.set_facecolor("#152331")
ax_info.set_xticks([])
ax_info.set_yticks([])
info_text = ax_info.text(0.04, 0.96, "",
                            transform=ax_info.transAxes,
                            color="white", va="top", fontsize=9,
                            family="monospace")
ax_clear = fig.add_axes([0.73, 0.015, 0.24, 0.045])
clear_button = Button(ax_clear, 'Clear Cursors',
                        color="#344657", hovercolor="#54708A")
clear_button.label.set_color("white")

for control in (view_selector, channels, trigger_toggle, source_selector,
                edge_selector, active_measurement):
    for label_text in control.labels:
        label_text.set_color("white")

# Birlestirilen moduller: 3, 4, 5 ve 6. haftalar.
def write_info_panel(message):
    info_text.set_text(message)
    fig.canvas.draw_idle()


cursors = CursorMeasurement(fig, time_values, ch1, ch2,
                       info_callback=write_info_panel)
trigger = TriggerController(fig, time_values, ch1, ch2)
xy = XYMode(fig, time_values, ch1, ch2, volt_div=2.0,
            xy_sample_duration=0.04)
position_controller = ChannelPosition(fig, ch1, ch2)

# Kayit modulu figuru ve ham sinyalleri alir; var olan sinyali degistirmez.
exporter = ExportManager(fig, time_values, ch1, ch2, xy=xy)


def refresh_graph():
    """Eksen -> trigger -> imlec -> konum sirasiyla goruntuyu yenile."""
    update_scales(fig, volt_slider.val, time_slider.val)
    trigger.update(volt_slider.val, time_slider.val)
    xy.update_scale(volt_slider.val)
    cursors.clear()
    position_controller.apply(volt_slider.val, cursors=cursors, trigger=trigger)
    if xy.active:
        write_info_panel(
            'XY MODE\nCH1 = X, CH2 = Y\nPosition offset\napplies only in\nTime mode.'
        )


def scale_changed(value):
    refresh_graph()


def position_changed(value):
    position_controller.set_position("CH1", pos1_slider.val)
    position_controller.set_position("CH2", pos2_slider.val)
    refresh_graph()


def on_auto_scale_clicked(event):
    statuses = channels.get_status()
    visible = {name for name, status in zip(("CH1", "CH2"), statuses) if status}
    suitable_scale = position_controller.auto_volt_div(visible_channels=visible, xy_mode_active=xy.active)
    volt_slider.set_val(suitable_scale)  # on_changed -> grafigi_yenile()


def visibility_changed(label_text):
    statuses = channels.get_status()
    update_channels(fig, show_ch1=statuses[0], show_ch2=statuses[1])
    xy.update_channel_states(*statuses)
    refresh_graph()


def source_changed(label_text):
    trigger.configure(channel=label_text)
    refresh_graph()


def edge_changed(label_text):
    trigger.configure(edge=label_text)
    refresh_graph()


def level_changed(value):
    trigger.configure(level=value)
    refresh_graph()


def toggle_trigger(label_text):
    trigger.configure(active=trigger_toggle.get_status()[0])
    refresh_graph()


def measurement_channel_changed(label_text):
    cursors.set_channel(label_text)
    position_controller.apply(volt_slider.val, cursors=cursors, trigger=trigger)
    if xy.active:
        write_info_panel('XY MODE\nTime cursors\nare disabled in this mode.')


def on_clear_clicked(event):
    cursors.clear()
    if xy.active:
        write_info_panel('XY MODE\nTime cursors\nare disabled in this mode.')


def view_changed(mode):
    cursors.clear()
    xy.set_mode(mode)
    refresh_graph()


def update_save_status(message, error=False):
    save_message.set_color("#FFB3A7" if error else "#A8F0D0")
    save_message.set_text(message)
    fig.canvas.draw_idle()


def on_png_clicked(event):
    try:
        path = exporter.save_png()
        print('PNG saved:', path)
        update_save_status(f"PNG saved: {path.name}")
    except (OSError, ValueError) as error:
        print('PNG save error:', error)
        update_save_status(f"PNG error: {error}", error=True)


def on_csv_clicked(event):
    try:
        path, row_count = exporter.save_csv(channels.get_status())
        print(f"CSV saved: {path} ({row_count} data rows)")
        update_save_status(f"CSV saved: {row_count} rows; {path.name}")
    except (OSError, ValueError) as error:
        print('CSV save error:', error)
        update_save_status(f"CSV error: {error}", error=True)


png_button.on_clicked(on_png_clicked)
csv_button.on_clicked(on_csv_clicked)

volt_slider.on_changed(scale_changed)
time_slider.on_changed(scale_changed)
pos1_slider.on_changed(position_changed)
pos2_slider.on_changed(position_changed)
auto_button.on_clicked(on_auto_scale_clicked)
channels.on_clicked(visibility_changed)
source_selector.on_clicked(source_changed)
edge_selector.on_clicked(edge_changed)
level_slider.on_changed(level_changed)
trigger_toggle.on_clicked(toggle_trigger)
active_measurement.on_clicked(measurement_channel_changed)
clear_button.on_clicked(on_clear_clicked)
view_selector.on_clicked(view_changed)

refresh_graph()

print('WEEK 7: Save PNG and Save CSV buttons have been added.')
print('Files are written to the exports/ subfolder next to the Python files.')
print('CSV stores physical/raw voltages, not Position offsets.')
print('CSV exports the visible time interval in Time mode, and XY samples in XY mode.')
print('PNG saves the Figure currently visible on screen.')
plt.show()
