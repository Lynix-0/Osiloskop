"""5. hafta: Zaman ve XY (Lissajous) görünümü arasında geçiş.

Bu sınıf mevcut sinyal örneklerini kullanır. CH1, X eksenine; CH2, Y
 eksenine yerleştirilir. Önceki haftaların modülleri değiştirilmez.
"""

import numpy as np


class XYMode:
    """Aynı Figure üzerinde bağımsız bir XY eksenini yönetir."""

    def __init__(self, fig, time_values, ch1, ch2, volt_div=2.0,
                 xy_sample_duration=0.04):
        self.fig = fig
        self.ax_time = fig.axes[0]
        self.time_values = np.asarray(time_values, dtype=float)
        self.ch1 = np.asarray(ch1, dtype=float)
        self.ch2 = np.asarray(ch2, dtype=float)

        if any(d.ndim != 1 for d in (self.time_values, self.ch1, self.ch2)):
            raise ValueError('Time, CH1 and CH2 must be one-dimensional arrays.')
        if len(self.time_values) < 2 or len(self.time_values) != len(self.ch1) or len(self.time_values) != len(self.ch2):
            raise ValueError('All three arrays must have the same length and at least two samples.')
        if not all(np.all(np.isfinite(d)) for d in (self.time_values, self.ch1, self.ch2)):
            raise ValueError('Data must contain only finite values.')
        if np.any(np.diff(self.time_values) <= 0):
            raise ValueError('Time values must be strictly increasing.')
        if not np.isfinite(xy_sample_duration) or xy_sample_duration <= 0:
            raise ValueError('XY sample duration must be positive and finite.')

        # XY modu, dosyadaki bütün 0.8 saniyeyi üst üste çizmek yerine
        # ilk 0.04 saniyeyi kullanır. Bu, 50 Hz için iki periyottur.
        selected = self.time_values < (self.time_values[0] + xy_sample_duration)
        if np.count_nonzero(selected) < 2:
            raise ValueError('Not enough samples in the selected XY time interval.')
        self.xy_x = self.ch1[selected]
        self.xy_y = self.ch2[selected]

        # Eski zaman eksenini BOZMADAN aynı yere ikinci bir eksen yerleştir.
        self.ax_xy = fig.add_axes(self.ax_time.get_position().bounds,
                                  label='xy_mode_axes')
        self.ax_xy.set_facecolor("#0D1823")
        self.ax_xy.tick_params(colors="white", labelsize=9)
        for spine in self.ax_xy.spines.values():
            spine.set_color("#8EA4B6")
        self.ax_xy.grid(True, color="#344657", linewidth=0.7)
        self.ax_xy.axhline(0, color="#73899B", linewidth=0.8, linestyle="--")
        self.ax_xy.axvline(0, color="#73899B", linewidth=0.8, linestyle="--")

        (self.xy_line,) = self.ax_xy.plot(
            self.xy_x, self.xy_y, color="#B9A0FF", linewidth=1.8,
            label="CH2(CH1)"
        )
        (self.start_point,) = self.ax_xy.plot(
            [self.xy_x[0]], [self.xy_y[0]], marker="o", linestyle="None",
            markerfacecolor="#FFD36A", markeredgecolor="#111B28",
            markersize=7, label='Start'
        )
        self.warning_text = self.ax_xy.text(
            0.5, 0.5, "", transform=self.ax_xy.transAxes,
            ha="center", va="center", color="#FFD36A", fontsize=12,
            bbox={"facecolor": "#152331", "edgecolor": "none", "alpha": 0.9}
        )
        self.ax_xy.set_title('XY Mode - Lissajous', color="white", pad=12)
        self.ax_xy.set_xlabel('CH1 Voltage (V) - X', color="white")
        self.ax_xy.set_ylabel('CH2 Voltage (V) - Y', color="white")
        self.ax_xy.legend(loc="upper right", facecolor="#152331",
                          edgecolor="#344657", labelcolor="white")

        self.active = False
        self.ch1_visible = True
        self.ch2_visible = True
        self.update_scale(volt_div)
        self.ax_xy.set_visible(False)  # Program zaman modunda başlasın.

    def update_scale(self, volt_div):
        """XY eksenlerinde eşit Volt/Div ölçeği uygular."""
        if not np.isfinite(volt_div) or volt_div <= 0:
            raise ValueError('Volt/Div must be positive and finite.')
        self.ax_xy.set_xlim(-4 * volt_div, 4 * volt_div)
        self.ax_xy.set_ylim(-4 * volt_div, 4 * volt_div)
        self.ax_xy.set_xticks(np.arange(-4, 5) * volt_div)
        self.ax_xy.set_yticks(np.arange(-4, 5) * volt_div)
        self.fig.canvas.draw_idle()

    def update_channel_states(self, ch1_visible=True, ch2_visible=True):
        """XY eğrisi ancak CH1 ve CH2 birlikte açıksa gösterilir."""
        self.ch1_visible = bool(ch1_visible)
        self.ch2_visible = bool(ch2_visible)
        both_visible = self.ch1_visible and self.ch2_visible
        self.xy_line.set_visible(both_visible)
        self.start_point.set_visible(both_visible)
        self.warning_text.set_text(
            'Both CH1 and CH2 must be enabled for XY mode.' if not both_visible else ""
        )
        self.fig.canvas.draw_idle()

    def set_mode(self, mode):
        """Zaman ya da XY görünümünü, önceki verileri silmeden açar."""
        if mode not in ('Time', "XY"):
            raise ValueError("Mode must be 'Time' or 'XY'.")
        self.active = (mode == "XY")
        self.ax_time.set_visible(not self.active)
        self.ax_xy.set_visible(self.active)
        self.fig.canvas.draw_idle()
