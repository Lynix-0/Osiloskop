def validate_number(value, name="Değer"):
    """Girilen değerin boş olmadığını ve sayıya çevrilebildiğini doğrular."""
    if value is None or str(value).strip() == "":
        raise ValueError(f"{name} boş bırakılamaz!")

    try:
        return float(value)
    except ValueError:
        raise ValueError(f"{name} sayısal bir değer olmalıdır!")

def validate_frequency(frequency):
    """Girilen değerin negatif veya sıfıra eşit olmadığını doğrular."""
    freq = validate_number(frequency,"Frekans")

    if freq <=0:
        raise ValueError("Frekans sıfırdan büyük olmalıdır!")

    return freq

def validate_amplitude(amplitude):
    amp = validate_number(amplitude,"Genlik")

    if amp <0:
        raise ValueError("Genlik negatif olamaz!")

    return amp

def validate_wave_type(wave_type):
    """Dalga türünün sine, square veya triangle olduğunu doğrular."""
    if wave_type is None or str(wave_type).strip() == "":
        raise ValueError("Dalga türü boş bırakılamaz!")

    wave = str(wave_type).strip().lower()
    valid_waves = ["sine", "square", "triangle"]

    if wave not in valid_waves:
        raise ValueError(f"Geçersiz dalga türü: '{wave_type}'. Sadece {valid_waves} kullanılabilir!")

    return wave


def validate_signal_parameters(frequency, amplitude, phase_deg=0.0, offset=0.0, wave_type="sine"):
    """Arayüzden gelen tüm sinyal parametrelerini tek seferde doğrular."""
    freq = validate_frequency(frequency)
    amp = validate_amplitude(amplitude)
    phase = validate_number(phase_deg, "Faz açısı")
    dc_offset = validate_number(offset, "DC Ofset")
    wave = validate_wave_type(wave_type)

    return {
        "frequency": freq,
        "amplitude": amp,
        "phase_deg": phase,
        "offset": dc_offset,
        "wave_type": wave,
    }