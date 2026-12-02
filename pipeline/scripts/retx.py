# re-transcribe short windows of a raw audio with beam search: retx.py N s1-e1 s2-e2 ...
import sys, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('/root/.cache/huggingface/hub/models--mobiuslabsgmbh--faster-whisper-large-v3-turbo/snapshots/0a363e9161cbc7ed1431c9597a8ceaf0c4f78fcf', device='cpu', compute_type='int8', cpu_threads=4)
wf = wave.open(f'work/a{sys.argv[1]}.wav'); sr = wf.getframerate(); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
for r in sys.argv[2:]:
    a, b = map(float, r.split('-'))
    for lang in ('hi', 'en'):
        segs, _ = m.transcribe(x[int(a * sr):int(b * sr)], language=lang, beam_size=5, vad_filter=False, condition_on_previous_text=False)
        print(r, lang, ' | '.join(f'{s.start + a:.1f}:{s.text}' for s in segs), flush=True)
