from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IMMDeviceEnumerator, IMMDevice, IAudioEndpointVolume
import subprocess
import time
import comtypes

# C:\Users\kerem\Downloads\soundvolumeview-x64\SoundVolumeView.exe


sv_path = r"C:\Users\kerem\Downloads\soundvolumeview-x64\SoundVolumeView.exe"

def increase_boost(boost_change):
    subprocess.run([sv_path, "/ChangeVolumeDecibel", "Microphone Boost", str(boost_change)])


def set_microphone_volume(level: float):
    print(level)
    enumerator = AudioUtilities.GetDeviceEnumerator()
    mic = enumerator.GetDefaultAudioEndpoint(1, 1)
    volume = mic.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(volume, POINTER(IAudioEndpointVolume))
    volume.SetMasterVolumeLevelScalar(level, None)



def main():
    initial_boost = 0.0
    initial_volume = 0.5
    for i in range(1, 11):
        time.sleep(8)
        initial_volume += 0.05
        set_microphone_volume(initial_volume)
        if i%3==0:
            initial_boost += 10.0
            increase_boost(initial_boost)
if __name__ == "__main__":
    main()
