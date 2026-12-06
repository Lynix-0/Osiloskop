"""4. hafta: Statik sinyal verisi üzerinde yazılımsal tetikleme.

Tetikleme, sinyali yeniden üretmez; görüntülenen zaman penceresini
seçilen eşik geçişine hizalar. Gerçek zamanlı osiloskop değildir.
"""

import numpy as np


class TriggerController:
    """CH1/CH2'de yükselen veya düşen eşik geçişi bulur."""

    def __init__(self, fig, time_values, ch1, ch2=None, pretrigger_ratio=0.25):
        self.fig = fig
        self.ax = fig.axes[0]
        self.time_values = np.asarray(time_values, dtype=float)
        self.signals = {"CH1": np.asarray(ch1, dtype=float)}
        if ch2 is not None:
            self.signals["CH2"] = np.asarray(ch2, dtype=float)

        if self.time_values.ndim != 1 or len(self.time_values) < 2:
            raise ValueError('A one-dimensional time array with at least two samples is required.')
        if not np.all(np.isfinite(self.time_values)) or np.any(np.diff(self.time_values) <= 0):
            raise ValueError('Time values must be finite and increasing.')
        for channel, data in self.signals.items():
            if data.ndim != 1 or len(data) != len(self.time_values):
                raise ValueError(f"{channel} must have the same length as the time array.")
            if not np.all(np.isfinite(data)):
                raise ValueError(f"{channel} must contain finite voltage values.")
        if not 0 < pretrigger_ratio < 1:
            raise ValueError('Pre-trigger ratio must be between 0 and 1.')

        self.pretrigger_ratio = pretrigger_ratio
        self.channel = "CH1"
        self.edge = 'Rising'
        self.level = 0.0  # Volt
        self.active = True
        self.last_trigger_time = None

        # Buradaki etiketler kanal cizgileriyle karismaz: '_' ile basliyorlar.
        self.threshold_line = self.ax.axhline(
            0, color="#FFAA66", linestyle=":", linewidth=1.4,
            label='_trigger_threshold'
        )
        self.trigger_line = self.ax.axvline(
            0, color="#FFAA66", linestyle="--", linewidth=1.9,
            visible=False, label='_trigger_time'
        )
        (self.marker,) = self.ax.plot(
            [], [], linestyle="None", marker="D", markersize=8,
            color="#FFAA66", visible=False, zorder=9, label='_trigger_point'
        )
        self.info_text = self.ax.text(
            0.015, 0.96, "", transform=self.ax.transAxes,
            color="#FFC993", fontsize=9, va="top",
            bbox={"facecolor": "#102231", "alpha": 0.85, "edgecolor": "none"},
        )

    def configure(self, channel=None, edge=None, level=None, active=None):
        """Kullanıcının tetikleme tercihlerinin güncellenmesi."""
        if channel is not None:
            if channel not in self.signals:
                raise ValueError('No signal exists for this channel.')
            self.channel = channel
        if edge is not None:
            if edge not in ('Rising', 'Falling'):
                raise ValueError("Edge must be 'Rising' or 'Falling'.")
            self.edge = edge
        if level is not None:
            if not np.isfinite(level):
                raise ValueError('Threshold value must be finite.')
            self.level = float(level)
        if active is not None:
            self.active = bool(active)

    def find_threshold_crossing(self, window_duration):
        """Pencereyi ekrana sigdiran ilk gecerli esik gecisini bulur.

        İki ardışık örnek arasındaki geçiş zamanını doğrusal enterpolasyonla
        tahmin eder. Kendi başına grafiği değiştirmez.
        """
        signal = self.signals[self.channel]
        before = signal[:-1]
        after = signal[1:]

        if self.edge == 'Rising':
            condition = (before < self.level) & (after >= self.level)
        else:
            condition = (before > self.level) & (after <= self.level)

        start_limit = self.time_values[0] + self.pretrigger_ratio * window_duration
        end_limit = self.time_values[-1] - (1 - self.pretrigger_ratio) * window_duration

        for index in np.flatnonzero(condition):
            t0, t1 = self.time_values[index:index + 2]
            y0, y1 = signal[index:index + 2]
            # Kosul nedeniyle y1 != y0: kesişim oranı hesaplanabilir.
            fraction = (self.level - y0) / (y1 - y0)
            trigger_time = float(t0 + fraction * (t1 - t0))
            if start_limit <= trigger_time <= end_limit:
                return trigger_time
        return None

    def update(self, volt_div, time_div):
        """Tetik zamanını bulup yalnızca görünür X aralığını değiştirir."""
        if not np.isfinite(time_div) or not np.isfinite(volt_div):
            raise ValueError('Scale values must be finite numbers.')
        if time_div <= 0 or volt_div <= 0:
            raise ValueError('Scale values must be positive.')

        window_duration = 10 * time_div
        self.threshold_line.set_ydata([self.level, self.level])
        self.threshold_line.set_visible(self.active)
        self.trigger_line.set_visible(False)
        self.marker.set_visible(False)
        self.last_trigger_time = None

        if not self.active:
            self.info_text.set_text('Trigger OFF - the time axis starts at zero')
            self.fig.canvas.draw_idle()
            return None

        # Kanalın görünürlüğünü 2. haftanın çizgisinden öğren.
        source_line = next(
            (c for c in self.ax.lines if c.get_label() == self.channel), None
        )
        if source_line is None or not source_line.get_visible():
            self.info_text.set_text('Trigger: Selected channel hidden - no alignment applied')
            self.fig.canvas.draw_idle()
            return None

        trigger_time = self.find_threshold_crossing(window_duration)
        if trigger_time is None:
            self.info_text.set_text('Trigger: No valid threshold crossing found')
            self.fig.canvas.draw_idle()
            return None

        # Tetik anı pencerenin %25'inde görünecek.
        window_start = trigger_time - self.pretrigger_ratio * window_duration
        self.ax.set_xlim(window_start, window_start + window_duration)
        self.ax.set_xticks(window_start + np.arange(11) * time_div)
        self.trigger_line.set_xdata([trigger_time, trigger_time])
        self.trigger_line.set_visible(True)
        self.marker.set_data([trigger_time], [self.level])
        self.marker.set_visible(True)
        self.last_trigger_time = trigger_time
        self.info_text.set_text(
            f"Trigger: {self.channel} | {self.edge} | "
            f"{self.level:+g} V | t={trigger_time * 1000:.2f} ms"
        )
        self.fig.canvas.draw_idle()
        return trigger_time
