"""Sanal osiloskobun grafik modülü (2. hafta).

Bu dosya yalnızca sinyalleri görüntüler; sinyal üretimi başka modüldedir.
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_channels(time_values, ch1, ch2=None, volt_div=2.0, time_div=0.01):
    """Sinyal verilerinden iki kanallı bir osiloskop grafiği oluşturur.

    zaman: saniye cinsinden zaman dizisi
    ch1/ch2: volt cinsinden gerilim dizileri
    volt_div: her dikey bölmenin gerilim karşılığı (V/div)
    time_div: her yatay bölmenin zaman karşılığı (s/div)
    """
    time_values = np.asarray(time_values, dtype=float)
    ch1 = np.asarray(ch1, dtype=float)

    # 1 boyutlu ve eşit uzunlukta veri gelmesi gerekiyor.
    if time_values.ndim != 1 or ch1.ndim != 1:
        raise ValueError('Time and CH1 must be one-dimensional arrays.')
    if len(time_values) == 0 or len(time_values) != len(ch1):
        raise ValueError('Time and CH1 arrays must have the same nonzero length.')
    if ch2 is not None:
        ch2 = np.asarray(ch2, dtype=float)
        if ch2.ndim != 1 or len(ch2) != len(time_values):
            raise ValueError('CH2 must have the same length as the time array.')

    if not np.all(np.isfinite(time_values)) or not np.all(np.isfinite(ch1)):
        raise ValueError('Time and CH1 must contain finite numeric values.')
    if ch2 is not None and not np.all(np.isfinite(ch2)):
        raise ValueError('CH2 must contain finite numeric values.')

    # İlk hafta yaptığımız gibi Figure ve Axes oluşturuyoruz.
    fig, ax = plt.subplots(figsize=(11, 5.5))
    fig.patch.set_facecolor("#152331")
    ax.set_facecolor("#0D1823")

    # CH1 zorunlu, CH2 isteğe bağlı.
    ax.plot(time_values, ch1, color="#68F6AA", linewidth=1.8, label="CH1")
    if ch2 is not None:
        ax.plot(time_values, ch2, color="#FFD36A", linewidth=1.6, label="CH2")

    ax.grid(True, color="#344657", linewidth=0.7)
    ax.axhline(0, color="#7D8D99", linewidth=0.8, linestyle="--")
    ax.set_xlabel('Time (s)', color="white")
    ax.set_ylabel('Voltage (V)', color="white")
    ax.tick_params(colors="white", labelsize=9)
    for spine in ax.spines.values():
        spine.set_color("#8EA4B6")
    ax.legend(facecolor="#152331", edgecolor="#344657", labelcolor="white")

    # İlk ayarları da aynı yardımcı fonksiyon uygulasın.
    update_scales(fig, volt_div, time_div)
    fig.tight_layout()
    return fig


def update_scales(fig, volt_div, time_div):
    """Mevcut grafiğin eksen ölçeklerini değiştirir; sinyal verisini değiştirmez."""
    if not np.isfinite(volt_div) or not np.isfinite(time_div):
        raise ValueError('Scale values must be finite numbers.')
    if volt_div <= 0 or time_div <= 0:
        raise ValueError('Volt/Div and Time/Div must be greater than zero.')

    ax = fig.axes[0]  # İlk Axes, asıl osiloskop grafiğidir.

    # Ekran: 10 yatay bölme, 8 dikey bölme.
    ax.set_xlim(0, 10 * time_div)
    ax.set_xticks(np.arange(11) * time_div)
    ax.set_ylim(-4 * volt_div, 4 * volt_div)
    ax.set_yticks(np.arange(-4, 5) * volt_div)

    ax.set_title(
        f"Virtual Oscilloscope | {time_div * 1000:g} ms/div | {volt_div:g} V/div",
        color="white", pad=12,
    )
    fig.canvas.draw_idle()  # Grafik penceresinin yeniden çizilmesini ister.


def update_channels(fig, show_ch1=True, show_ch2=True):
    """Var olan sinyal çizgilerini gösterir veya gizler."""
    ax = fig.axes[0]
    for line in ax.lines:
        if line.get_label() == "CH1":
            line.set_visible(show_ch1)
        elif line.get_label() == "CH2":
            line.set_visible(show_ch2)

    # Gizli kanalı açıklama kutusunda da daha soluk göster.
    legend = ax.get_legend()
    if legend is not None:
        for label_text in legend.get_texts():
            if label_text.get_text() == "CH1":
                label_text.set_alpha(1 if show_ch1 else 0.35)
            elif label_text.get_text() == "CH2":
                label_text.set_alpha(1 if show_ch2 else 0.35)

    fig.canvas.draw_idle()
