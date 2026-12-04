
import numpy as np
import soundfile as sf
from scipy.signal import spectrogram


def analyze_audio(audio_path):
    try:
        audio, sample_rate = sf.read(audio_path)

        if audio.ndim > 1:
            audio = np.mean(audio, axis=1)

        duration = len(audio) / sample_rate

        frequencies, times, power = spectrogram(
            audio,
            fs=sample_rate
        )

        return {
            "sample_rate": int(sample_rate),
            "duration_seconds": round(
                float(duration), 2
            ),
            "number_of_samples": len(audio),
            "waveform_min": round(
                float(np.min(audio)), 4
            ),
            "waveform_max": round(
                float(np.max(audio)), 4
            ),
            "spectrogram_shape": list(power.shape),
            "frequencies_count": len(frequencies),
            "time_segments": len(times)
        }

    except Exception as error:
        return {"error": str(error)}
