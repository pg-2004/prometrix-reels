"""Evens out the picked voice takes (same speech loudness for both people) and makes a quiet room tone.  python level.py"""
import numpy as np, subprocess, wave
from pathlib import Path
from sync import env
SR = 44100
PICK = {"w1_open": "w1_open_1", "p1_welcome": "p1_welcome_2", "d1_thanks": "d1_thanks_1", "p2_joke": "p2_joke_1", "d2_both": "d2_both_1",
        "p_show": "p_show_2", "p_guest": "p_guest_2", "d_thanks8": "d_thanks8_2", "p_joke": "p_joke_2", "d_dono": "d_dono_2", "p_blink": "p_blink_2", "d_blink": "d_blink_2",
        "p_sach": "p_sach_2", "d_common": "d_common_2", "w_wahin_d": "w_wahin_d_1", "w_wahin_p": "w_wahin_p_2", "p_number": "p_number_1", "d_cat1": "d_cat1_1", "d_cat2": "d_cat2_1", "p_pakne": "p_pakne_2",
        # part 3 (d_vis3 is read by the clone over the visual, so its tone is matched first: tone.py)
        "d_myth": "d_myth_v_1", "d_aajkal": "d_aajkal_1", "w_decide2_d": "w_decide2_d_2", "w_decide2_p": "w_decide2_p_2", "p_lasik": "p_lasik_2", "d_lasik1_a": "d_lasik1_a_2", "d_umar": "d_umar_2",
        "d_lasik1_b": "d_lasik1_b_1", "d_lasik2": "d_lasik2_1", "p_femto": "p_femto_2", "d_vis3": "d_vis3_tone",
        # part 4
        "d_kaunsa": "d_kaunsa_1", "p_retina": "p_retina_2", "d_retina1": "d_retina1_2", "d_retina2": "d_retina2_1", "w_tabbhi_p": "w_tabbhi_p2_1", "w_tabbhi_d": "w_tabbhi_d2_1",
        "d_symptoms": "d_symptoms_1", "p_close": "p_close_2", "w_thanks_p": "w_thanks_p_1", "w_thanks_d": "w_thanks_d_2", "d_vis4": "d_vis4_tone", "p_bye": "p_bye_tone"}
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, np.float32).astype(float)
def save(f, x):
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
if __name__ == "__main__":
    for k, t in PICK.items():
        x = load(next(Path("out/vo").glob(f"{t}.*"))); n = 441; r = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); on = r > r.max() * 0.1
        g = 10 ** (-18.5 / 20) / np.sqrt((r[on] ** 2).mean()); y = x * g; y = np.where(abs(y) > 0.6, np.sign(y) * (0.6 + 0.25 * np.tanh((abs(y) - 0.6) / 0.25)), y)
        save(f"out/lvl/{k}.wav", y); print(k, t, f"gain {20*np.log10(g):+.1f} dB, peak {20*np.log10(abs(y).max()):.1f}")
    rng = np.random.default_rng(3); w = rng.normal(0, 1, SR * 60); f = np.fft.rfft(w); q = np.fft.rfftfreq(len(w), 1 / SR)
    f *= 1 / np.sqrt(1 + (q / 180) ** 2) * (q > 40) / (1 + (q / 5000) ** 4); b = np.fft.irfft(f); save("out/lvl/room60.wav", b / np.sqrt((b ** 2).mean()) * 10 ** (-56 / 20))
