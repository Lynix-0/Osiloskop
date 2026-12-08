"""7. hafta: Osiloskop ekranini PNG, sinyal verilerini CSV olarak kaydet.

PNG: Matplotlib Figure'in mevcut gorunumu (kontroller dahil).
CSV: Zaman modunda GORUNUR zaman araligindaki HAM kanal verileri.
     XY modunda XYModu'nun cizdigi orneklerin HAM X/Y gerilimleri.
Position/Volt-Per-Div gibi GORSEL ayarlar sinyal verisini degistirmez.
"""

from datetime import datetime
from pathlib import Path

import numpy as np


class ExportManager:
    """Osiloskop grafiğini PNG formatında kaydeder"""

    def __init__(self, fig, directory=None):
        self.fig = fig
        self.directory = (Path(directory) if directory is not None
                       else Path(__file__).resolve().parent / 'exports')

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