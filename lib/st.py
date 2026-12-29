import sherpa_onnx as so,numpy as np,glob,v,re
d=glob.glob('x/*supertonic-3*')[0]+'/'
g=lambda k:[f for f in glob.glob(d+'*') if k in f][0]
m=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=2,supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=g('duration'),text_encoder=g('text_encoder'),vector_estimator=g('vector'),vocoder=g('vocoder'),tts_json=g('tts.json'),unicode_indexer=g('indexer'),voice_style=g('voice')))))
def say(s,sid,sp=1.05,steps=16):
    c=so.GenerationConfig();c.sid=sid;c.speed=sp;c.num_steps=steps;c.silence_scale=1.0;c.extra={'lang':'fr'}
    a=m.generate(s,c);return v.trim(np.array(a.samples,dtype=np.float32),a.sample_rate),a.sample_rate
w='x/sherpa-onnx-whisper-small/small-'
asr=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='fr')
def hear(x,sr):
    s=asr.create_stream();s.accept_waveform(sr,np.ascontiguousarray(np.concatenate([x,np.zeros(sr,dtype=np.float32)])));asr.decode_stream(s);return s.result.text
