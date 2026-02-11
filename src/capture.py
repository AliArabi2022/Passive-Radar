
import numpy as np
from rtlsdr import RtlSdr
import time
import yaml
from tqdm import tqdm

# بارگذاری تنظیمات از config.yaml
with open('../config/config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# تنظیمات کلی
SAMPLE_RATE = config['sample_rate']      # مثلاً 2.4e6
CENTER_FREQ  = config['center_freq']     # 100e6
GAIN         = config['gain']            # مثلاً 49.6
NUM_SAMPLES  = config['num_samples']     # تعداد نمونه‌ها برای هر ضبط

def init_sdr(device_index=0):
    """راه‌اندازی یک RTL-SDR"""
    sdr = RtlSdr(device_index=device_index)
    sdr.sample_rate = SAMPLE_RATE
    sdr.center_freq = CENTER_FREQ
    sdr.gain = GAIN
    sdr.set_agc_mode(False)  # معمولاً خاموش برای کنترل بهتر
    return sdr

def capture_reference(duration_sec=10):
    """ضبط سیگنال مرجع (آنتن پشت بام)"""
    print("Starting reference capture...")
    sdr_ref = init_sdr(device_index=0)   # فرض: دستگاه اول = reference
    
    num_samples = int(duration_sec * SAMPLE_RATE)
    ref_samples = np.zeros(num_samples, dtype=np.complex64)
    
    with tqdm(total=num_samples, desc="Ref") as pbar:
        def callback(samples, context):
            nonlocal ref_samples, pbar
            ref_samples = np.concatenate((ref_samples, samples))
            pbar.update(len(samples))
            return samples
        
        sdr_ref.read_samples_async(callback, num_samples)
    
    sdr_ref.close()
    return ref_samples[:num_samples]   # برش به اندازه دقیق

def capture_surveillance(duration_sec=10):
    """ضبط سیگنال نظارتی (آنتن داخل خانه)"""
    print("Starting surveillance capture...")
    sdr_surv = init_sdr(device_index=1)   # دستگاه دوم = surveillance
    
    num_samples = int(duration_sec * SAMPLE_RATE)
    surv_samples = np.zeros(num_samples, dtype=np.complex64)
    
    # مشابه capture_reference اما برای دستگاه دوم
    # ...
    
    sdr_surv.close()
    return surv_samples

def capture_both(duration_sec=10, save_path=None):
    """ضبط همزمان هر دو کانال (اگر sync نباشند، تقریبی)"""
    print(f"Capturing both channels for {duration_sec} seconds...")
    
    ref = capture_reference(duration_sec)
    surv = capture_surveillance(duration_sec)
    
    if save_path:
        np.savez(save_path, ref=ref, surv=surv)
        print(f"Saved to {save_path}")
    
    return ref, surv

if __name__ == "__main__":
    # مثال اجرا
    ref_iq, surv_iq = capture_both(duration_sec=15, save_path="../data/capture_100mhz.npz")
