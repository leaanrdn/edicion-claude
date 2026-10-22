# -*- coding: utf-8 -*-
"""Trim de silencios por VAD (energia + planitud espectral, excluyendo respiraciones),
replicando speech_bounds de la skill /edicion-aroll (§motor). Reemplaza el silencedetect crudo que
producia recortes raros. Uso:  from trim_vad import trim_bounds ; st,en = trim_bounds(clip)"""
import subprocess, tempfile, os
from pathlib import Path
def _dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],capture_output=True,text=True).stdout.strip())
def speech_bounds(clip):
    import numpy as np, librosa
    fd,wav=tempfile.mkstemp(suffix=".wav"); os.close(fd)
    subprocess.run(["ffmpeg","-y","-i",str(clip),"-ac","1","-ar","16000",wav],capture_output=True)
    y,sr=librosa.load(wav,sr=16000,mono=True)
    try: os.unlink(wav)
    except OSError: pass
    hop=160
    S=np.abs(librosa.stft(y,n_fft=512,hop_length=hop)); db=20*np.log10(np.sqrt((S**2).mean(axis=0))+1e-9)
    flat=librosa.feature.spectral_flatness(S=S)[0]; peak=np.percentile(db,95)
    voiced=(db>peak-22)&(flat<0.30); core=np.zeros_like(voiced); run=0
    for i in range(len(voiced)):
        if voiced[i]: run+=1
        else:
            if run>=6: core[i-run:i]=True
            run=0
    if run>=6: core[len(voiced)-run:]=True
    ci=np.where(core)[0]
    if not len(ci): return None,None
    return round(float(ci[0]*hop/sr),3), round(float((ci[-1]+1)*hop/sr),3)
def trim_bounds(clip, lead=0.12, trail=0.16):
    """(st,en) recortando cabeza/cola por VAD con handles. Fallback: clip entero."""
    cd=_dur(clip)
    try: ss,se=speech_bounds(clip)
    except Exception as ex: print("VAD fail, sin recorte:",ex); return 0.0,cd
    if ss is None: return 0.0,cd
    return max(0.0, ss-lead), min(cd, se+trail)
