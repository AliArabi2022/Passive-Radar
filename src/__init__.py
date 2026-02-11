Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> # src/__init__.py
... """Passive Radar processing toolkit using RTL-SDR."""
... 
... __version__ = "0.1.0"           # نسخه پروژه‌ات
... __author__ = "Ali Arabi Bavil"
... __description__ = "Bistatic passive radar for toy helicopter detection"
... 
... # چیزهایی که می‌خوای با یه import ساده در دسترس باشن
... from .capture import capture_ref, capture_surv
... from .processing import compute_ambiguity, cancel_direct_path
... from .detection import detect_doppler_shifts
... from .visualization import plot_range_doppler, plot_trajectory
... 
... # اگر خواستی از wildcard import پشتیبانی کنی (*)
... __all__ = [
...     "capture_ref",
...     "capture_surv",
...     "compute_ambiguity",
...     "cancel_direct_path",
...     "detect_doppler_shifts",
...     "plot_range_doppler",
...     "plot_trajectory",
]
