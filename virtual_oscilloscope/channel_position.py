"""6. hafta: Kanallarin ekranda dikey konumunu ve otomatik V/div ayarini yonetir.

Kanal konumu bir GORUNTULEME ayaridir. Kaydedilen gerilim dizileri
ve olcum/trigger hesaplamalarinda kullanilan gercek degerler degismez.
"""

import numpy as np
from matplotlib.transforms import Affine2D


class ChannelPosition:
    """CH1/CH2 cizgilerini veri degistirmeden ekranda kaydirir."""

    SCALE_STEPS = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0)
    USABLE_HALF_DIVISIONS = 3.6  # Ekranin yarisi 4 bolme; 0.4 bolme bosluk birak.

    def __init__(self, fig, ch1, ch2=None):
        self.fig = fig
        self.ax = fig.axes[0]
        self.signals = {"CH1": np.asarray(ch1, dtype=float)}
        if ch2 is not None:
            self.signals["CH2"] = np.asarray(ch2, dtype=float)

        for channel, data in self.signals.items():
            if data.ndim != 1 or len(data) == 0 or not np.all(np.isfinite(data)):
                raise ValueError(f"{channel} must be a nonempty array of finite numbers.")

        # 2. haftada cizilen esas kanal cizgilerini etiketlerine gore bul.
        self.channel_lines = {
            line.get_label(): line
            for line in self.ax.lines
            if line.get_label() in self.signals
        }
        if set(self.channel_lines) != set(self.signals):
            raise ValueError('The plot is missing CH1/CH2 channel lines.')

        self.position_div = {channel: 0.0 for channel in self.signals}
        self.volt_div = 2.0

    def set_position(self, channel, divisions):
        """Kanali -2 ile +2 bolme arasinda goruntu olarak kaydir."""
        if channel not in self.position_div:
            raise ValueError('Unknown channel.')
        if not np.isfinite(divisions) or not -2.0 <= divisions <= 2.0:
            raise ValueError('Position must be between -2 and +2 divisions.')
        self.position_div[channel] = float(divisions)

    def voltage_offset(self, channel):
        """Bolme cinsinden kaydirma miktarinin ekrandaki volt karsiligi."""
        return self.position_div[channel] * self.volt_div

    def apply(self, volt_div, cursors=None, trigger=None):
        """Cizgi ve isaretleri kaydir; gercek sinyal dizilerine dokunma."""
        if not np.isfinite(volt_div) or volt_div <= 0:
            raise ValueError('Volt/Div must be positive and finite.')
        self.volt_div = float(volt_div)

        for channel, line in self.channel_lines.items():
            offset = self.voltage_offset(channel)
            # Verinin Y degerini DEGISTIRMEDEN grafik cizimini kaydirir.
            line.set_transform(
                Affine2D().translate(0, offset) + self.ax.transData
            )

        if cursors is not None:
            # Imlec olcum sonucu gercek V(t) degeri olarak kalir.
            # Ancak isaret, ekranda kaydirilmis sinyalin uzerinde gorunur.
            active_channel = cursors.active_channel
            offset = self.voltage_offset(active_channel)
            for marker in cursors.markers:
                marker.set_transform(
                    Affine2D().translate(0, offset) + self.ax.transData
                )

        if trigger is not None:
            # Trigger hesabinda ham sinyal kullanilir; sadece gorsel
            # esik cizgisi ve tetik isareti kanal kaydirmasini izler.
            offset = self.voltage_offset(trigger.channel)
            display_threshold = trigger.level + offset
            trigger.threshold_line.set_ydata([display_threshold, display_threshold])
            if trigger.last_trigger_time is not None:
                trigger.marker.set_data(
                    [trigger.last_trigger_time], [display_threshold]
                )

        self.fig.canvas.draw_idle()

    def auto_volt_div(self, visible_channels=None, xy_mode_active=False):
        """Gorunen sinyallerin sigacagi en kucuk 0.5 V/div kademesini sec.

        XY modunda konum kaydirmalari etkisizdir: yalnizca ham X/Y verisi.
        Zaman modunda konum (bolme) + sinyal tepesi hesaba katilir.
        """
        if visible_channels is None:
            visible_channels = set(self.signals)
        else:
            visible_channels = set(visible_channels)

        if xy_mode_active:
            # XY cizimi icin her iki kanal gerekiyor.
            used_channels = set(self.signals)
        else:
            used_channels = visible_channels & set(self.signals)
            if not used_channels:
                return self.volt_div  # Hicbir kanal acik degilse koru.

        minimum_scale = 0.0
        for channel in used_channels:
            amplitude_limit = float(np.max(np.abs(self.signals[channel])))
            position_controller = 0.0 if xy_mode_active else abs(self.position_div[channel])
            minimum_scale = max(
                minimum_scale, amplitude_limit / (self.USABLE_HALF_DIVISIONS - position_controller)
            )

        for step in self.SCALE_STEPS:
            if step >= minimum_scale - 1e-10:
                return step
        return self.SCALE_STEPS[-1]  # Veri cok buyukse sinyale kirpma olabilir.
