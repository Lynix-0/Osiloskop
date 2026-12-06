"""7. hafta: Osiloskop ekranini PNG, sinyal verilerini CSV olarak kaydet.

PNG: Matplotlib Figure'in mevcut gorunumu (kontroller dahil).
CSV: Zaman modunda GORUNUR zaman araligindaki HAM kanal verileri.
     XY modunda XYModu'nun cizdigi orneklerin HAM X/Y gerilimleri.
Position/Volt-Per-Div gibi GORSEL ayarlar sinyal verisini degistirmez.
"""

import csv
from datetime import datetime
from pathlib import Path

import numpy as np


class ExportManager:
    """Mevcut Figure ve ham NumPy dizilerini farkli dosyalara kaydeder."""

    def __init__(self, fig, time_values, ch1, ch2=None, xy=None, directory=None):
        self.fig = fig
        self.ax = fig.axes[0]  # Asil zaman grafigi; kontrol eksenleri degil.
        self.time_values = np.asarray(time_values, dtype=float)
        self.signals = {"CH1": np.asarray(ch1, dtype=float)}
        if ch2 is not None:
            self.signals["CH2"] = np.asarray(ch2, dtype=float)
        self.xy = xy
        self.directory = (Path(directory) if directory is not None
                       else Path(__file__).resolve().parent / 'exports')

        if self.time_values.ndim != 1 or self.time_values.size < 2:
            raise ValueError('Time must be a one-dimensional array with at least two samples.')
        if not np.all(np.isfinite(self.time_values)) or np.any(np.diff(self.time_values) <= 0):
            raise ValueError('Time values must be finite and strictly increasing.')
        for name, array in self.signals.items():
            if (array.ndim != 1 or array.size != self.time_values.size
                    or not np.all(np.isfinite(array))):
                raise ValueError(f"{name} must have the same length as time and contain finite values.")

    def _file_path(self, kind, extension):
        """Her kayitta yeni dosya olustur; onceki kaydi ezme."""
        self.directory.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        return self.directory / f"oscilloscope_{kind}_{timestamp}.{extension}"

    def save_png(self):
        """Ekranda gorunen butun Figure'i PNG olarak kaydet."""
        path = self._file_path('screen', "png")
        self.fig.savefig(path, dpi=150, facecolor=self.fig.get_facecolor())
        return path

    def prepare_csv_data(self, channel_states=(True, True)):
        """Gorunen moda ve kanallara gore CSV basliklarini/sutunlarini uret.

        Geri donus: (basliklar, sutunlar) - sutunlar es boyutlu dizilerdir.
        """
        if len(channel_states) != 2:
            raise ValueError('Two channel visibility states are required for CH1 and CH2.')
        ch1_visible, ch2_visible = [bool(status) for status in channel_states]

        if self.xy is not None and self.xy.active:
            if "CH2" not in self.signals or not (ch1_visible and ch2_visible):
                raise ValueError('Both CH1 and CH2 must be visible to export XY data.')
            # XYModu ilk zaman orneklerinden bir kesit urettigi icin,
            # buradaki ilk N zaman degeri ayni gerilim ciftlerine aittir.
            x = np.asarray(self.xy.xy_x, dtype=float)
            y = np.asarray(self.xy.xy_y, dtype=float)
            if x.ndim != 1 or y.shape != x.shape or x.size > self.time_values.size:
                raise ValueError('XY sample arrays are incompatible.')
            return (['time_s', "CH1_X_V", "CH2_Y_V"],
                    [self.time_values[:x.size], x, y])

        # Zaman modunda sadece ekranda gorunen araligi kaydet.
        lower, upper = self.ax.get_xlim()
        if not np.isfinite(lower) or not np.isfinite(upper) or lower >= upper:
            raise ValueError('The visible time interval is invalid.')
        selected = (self.time_values >= lower) & (self.time_values <= upper)
        if not np.any(selected):
            raise ValueError('No samples found within the visible time interval.')

        headers = ['time_s']
        columns = [self.time_values[selected]]
        for channel, visible in (("CH1", ch1_visible), ("CH2", ch2_visible)):
            if visible and channel in self.signals:
                headers.append(f"{channel}_V")
                columns.append(self.signals[channel][selected])
        if len(headers) == 1:
            raise ValueError('Enable at least one channel before exporting CSV.')
        return headers, columns

    def save_csv(self, channel_states=(True, True)):
        """Verileri CSV'ye yaz; gerilimlerde Position etkisi bulunmaz."""
        headers, columns = self.prepare_csv_data(channel_states)
        path = self._file_path('data', "csv")
        with path.open("w", newline="", encoding="utf-8-sig") as file_handle:
            writer = csv.writer(file_handle)
            writer.writerow(headers)
            for row in zip(*columns):
                writer.writerow([f"{float(value):.12g}" for value in row])
        return path, len(columns[0])
