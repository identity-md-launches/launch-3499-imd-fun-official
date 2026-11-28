"""Render the original, understated electronic underscore."""
import wave
import numpy as np

RATE = 48000
LENGTH = 90
BEAT = 60 / 88
CHORDS = [(45, 52, 55, 59, 64), (41, 48, 52, 55, 60),
          (48, 55, 59, 62, 64), (43, 50, 53, 57, 62)]
mix = np.zeros((RATE * LENGTH, 2), np.float32)

def oscillator(note, time):
    return np.sin(time * 2 * np.pi * 440 * 2 ** ((note - 69) / 12))

def add(start, sound, pan=0):
    first = round(start * RATE)
    count = min(len(sound), len(mix) - first)
    if count > 0:
        mix[first:first+count] += sound[:count, None] * [0.7-pan*0.3, 0.7+pan*0.3]

def time(seconds):
    return np.arange(round(seconds * RATE)) / RATE

rng = np.random.default_rng(19)
for bar in range(34):
    start = bar * 4 * BEAT
    chord = CHORDS[bar % len(CHORDS)]
    t = time(4 * BEAT + .8)
    env = np.minimum(t / .5, 1) * np.minimum((t[-1] - t) / .8, 1)
    for i, note in enumerate(chord[1:]):
        pad = oscillator(note, t + .0012*np.sin(2*np.pi*(.11+i*.06)*t))
        add(start, .030 * env * pad, (i-1.5)/2)
    for step in range(8):
        u = time(1)
        note = chord[1 + (step * 3 + bar) % 4] + 12
        pluck = .045 * oscillator(note,u) * (1-np.exp(-u*150)) * np.exp(-u*6)
        add(start+step*BEAT/2, pluck, (-1)**step*.4)
        add(start+step*BEAT/2+.28, pluck*.23, (-1)**(step+1)*.7)
    for beat in range(4):
        u = time(.35)
        kick = np.sin(2*np.pi*(48*u+2*(1-np.exp(-u*22)))) * np.exp(-u*15)
        add(start+beat*BEAT, kick*.17)
        if beat in (0,2):
            u = time(BEAT)
            add(start+beat*BEAT, oscillator(chord[0]-12,u) * .12 * np.minimum(1,u*24) * np.exp(-u*3))
        u = time(.12)
        noise = np.diff(rng.standard_normal(len(u)+1)) * np.exp(-u*35)
        add(start+(beat+.5)*BEAT, noise*.014, .5)

with wave.open('test/scratch/music.wav','wb') as output:
    output.setparams((2,2,RATE,0,'NONE','not compressed'))
    output.writeframes(np.int16(np.clip(mix,-1,1)*32767).tobytes())
