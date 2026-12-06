"""3. hafta: Osiloskopta iki nokta arasindaki zaman/gerilim farkini olc.

Grafik modulune dokunmadan, Matplotlib'in fare olaylarini dinler.
"""

import numpy as np


class CursorMeasurement:
    """Secilen kanalin veri noktalarina iki olcum imleci yerlestirir."""

    def __init__(self, fig, time_values, ch1, ch2=None, info_callback=None):
        self.fig = fig
        self.ax = fig.axes[0]  # Cursor cizgilerinden once ilk eksen osiloskop eksenidir.
        self.time_values = np.asarray(time_values, dtype=float)
        self.signals = {"CH1": np.asarray(ch1, dtype=float)}
        if ch2 is not None:
            self.signals["CH2"] = np.asarray(ch2, dtype=float)

        # Fareyle secilecek gerilim, secili sinyalin orneklerinden alinacak.
        if self.time_values.ndim != 1 or len(self.time_values) == 0:
            raise ValueError('Time must be a nonempty one-dimensional array.')
        if np.any(np.diff(self.time_values) <= 0):
            raise ValueError('Time samples must be in increasing order.')
        if not np.all(np.isfinite(self.time_values)):
            raise ValueError('Time values must be finite.')
        for channel, data in self.signals.items():
            if data.ndim != 1 or len(data) != len(self.time_values):
                raise ValueError(f"{channel} and time arrays must have the same length.")
            if not np.all(np.isfinite(data)):
                raise ValueError(f"{channel} must contain finite numbers.")

        self.active_channel = "CH1"
        self.points = []  # A ve B: (zaman, gerilim) ciftleri
        self.info_callback = info_callback
        self.channel_lines = {
            line.get_label(): line
            for line in self.ax.lines
            if line.get_label() in self.signals
        }

        # Iki imlec: kesikli dikey cizgiler ve sinyal ustunde nokta isaretleri.
        self.cursor_lines = []
        self.markers = []
        for color_value in ("#FFFFFF", "#FF9CEE"):
            vertical_line = self.ax.axvline(0, color=color_value, linestyle="--",
                                     linewidth=1.6, visible=False, label='_cursor')
            (point_marker,) = self.ax.plot([], [], linestyle="None", marker="o",
                                   markersize=8, markerfacecolor=color_value,
                                   markeredgecolor="#111B28", zorder=8,
                                   label='_marker')
            point_marker.set_visible(False)
            self.cursor_lines.append(vertical_line)
            self.markers.append(point_marker)

        # Matplotlib fare olayina kendi fonksiyonumuzu bagliyoruz.
        self.connection_id = fig.canvas.mpl_connect("button_press_event", self.on_click)
        self.update_info()

    def set_channel(self, channel):
        """Aktif kanali degistirir; eski olcumler karismasin diye imlecleri siler."""
        if channel not in self.signals:
            raise ValueError('No data available for the selected channel.')
        self.active_channel = channel
        self.clear()

    def clear(self):
        """Imlec konumlarini temizler; sinyal verisine dokunmaz."""
        self.points.clear()
        for vertical_line, marker in zip(self.cursor_lines, self.markers):
            vertical_line.set_visible(False)
            marker.set_visible(False)
        self.update_info()
        self.fig.canvas.draw_idle()

    def on_click(self, event):
        """Yalnizca osiloskop grafigindeki sol fare tiklamalarini kabul eder."""
        if event.inaxes is not self.ax or event.button != 1 or event.xdata is None:
            return

        channel_line = self.channel_lines.get(self.active_channel)
        if channel_line is not None and not channel_line.get_visible():
            self.update_info('The selected channel is hidden. Enable it first.')
            return

        # Tiklanan x konumuna en yakin ornek secilir.
        if event.xdata < self.time_values[0] or event.xdata > self.time_values[-1]:
            return
        index = int(np.argmin(np.abs(self.time_values - event.xdata)))
        t = float(self.time_values[index])
        v = float(self.signals[self.active_channel][index])

        # Iki imlec doluysa ucuncu tiklama yeni A noktasini baslatir.
        if len(self.points) == 2:
            self.clear()
        self.points.append((t, v))
        k = len(self.points) - 1
        self.cursor_lines[k].set_xdata([t, t])
        self.cursor_lines[k].set_visible(True)
        self.markers[k].set_data([t], [v])
        self.markers[k].set_visible(True)
        self.update_info()
        self.fig.canvas.draw_idle()

    def measurement_info(self):
        """Gosterilecek olcumleri bir metin olarak hazirlar."""
        lines = [f"Selected: {self.active_channel}", ""]
        if len(self.points) == 0:
            lines.extend(['Click on the plot', 'to select point A.'])
        else:
            for name, (t, v) in zip(("A", "B"), self.points):
                lines.append(f"{name}: {t*1000:7.2f} ms")
                lines.append(f"   {v:+7.3f} V")
            if len(self.points) == 1:
                lines.extend(["", 'Select point B.'])
            else:
                (t1, v1), (t2, v2) = self.points
                delta_t = abs(t2 - t1)
                delta_v = v2 - v1
                lines.extend(["", f"Dt: {delta_t*1000:.2f} ms",
                                  f"DV: {delta_v:+.3f} V"])
                if delta_t > 0:
                    lines.append(f"1/Dt: {1 / delta_t:.2f} Hz")
                else:
                    lines.append('1/Dt: undefined')
        return "\n".join(lines)

    def update_info(self, warning=None):
        if self.info_callback is not None:
            self.info_callback(warning or self.measurement_info())
