import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Original trainer recordings are NOT in the repo (large). Put them in audio/source/ or set AEC_SRC_DIR.
SRC_DIR = _os.environ.get('AEC_SRC_DIR', _os.path.join(ROOT, 'audio', 'source')) + '/'
WORK = _os.environ.get('AEC_WORK_DIR', _os.path.join(ROOT, 'build')) + '/'
import subprocess, numpy as np, csv, json, os
SR = 48000
UP = SRC_DIR
SRC = {'P1': UP + 'C1534___C1535_audio.mp3', 'P2': UP + 'C1536_audio.mp3'}
SRCNAME = {'P1': 'C1534___C1535_audio.mp3 (Part 1 recording)', 'P2': 'C1536_audio.mp3 (Part 2 recording)'}
VO = _os.path.join(ROOT, 'audio', 'vo_clips') + '/'
OUT = WORK + 'out/'
os.makedirs(OUT, exist_ok=True)

def dec(path, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path]
    if af: cmd += ['-af', af]
    cmd += ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

TR_GAIN = 10 ** (-6.0 / 20)  # trainer -10 LUFS -> ~-16 LUFS
A = {k: dec(v) * TR_GAIN for k, v in SRC.items()}

def rms_frames(x, a, b, hop=0.01, win=0.02):
    best, bt = 1e9, a
    t = a
    while t <= b:
        i, j = int(t * SR), int((t + win) * SR)
        r = float(np.sqrt(np.mean(x[i:j] ** 2) + 1e-12))
        if r < best: best, bt = r, t + win / 2
        t += hop
    return bt

def snap(src, x, back=0.12, fwd=0.02):
    return rms_frames(A[src], max(0, x - back), x + fwd)

def vo_clip(id_):
    # trim silence at both ends, normalise loudness to -16 LUFS
    af = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,'
          'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,'
          'loudnorm=I=-15:TP=-1.5:LRA=11')
    return dec(VO + id_ + '.mp3', af)

def fade(x, ms=12):
    n = int(SR * ms / 1000)
    if len(x) > 2 * n:
        r = np.linspace(0, 1, n, dtype=np.float32)
        x[:n] *= r; x[-n:] *= r[::-1]
    return x

GAP_VO = 0.45  # silence placed on each side of a voiceover clip

def build(name, spec):
    parts, rows, t = [], [], 0.0
    prev_type = None
    for item in spec:
        if item[0] == 'VO':
            _, id_, label = item
            if parts: parts.append(np.zeros(int(SR * GAP_VO), np.float32)); t += GAP_VO
            x = fade(vo_clip(id_))
            rows.append(dict(type='Voiceover', id=id_, source=id_ + '.mp3', src_in='', src_out='',
                             tl_in=t, tl_out=t + len(x) / SR, what=label))
            parts.append(x); t += len(x) / SR
            parts.append(np.zeros(int(SR * GAP_VO), np.float32)); t += GAP_VO
        else:
            _, src, a, b, label = item
            sa, sb = snap(src, a), snap(src, b)
            x = fade(A[src][int(sa * SR):int(sb * SR)].copy())
            rows.append(dict(type='Trainer', id='', source=SRCNAME[src], src_in=sa, src_out=sb,
                             tl_in=t, tl_out=t + len(x) / SR, what=label))
            parts.append(x); t += len(x) / SR
        prev_type = item[0]
    y = np.concatenate(parts)
    y = np.clip(y, -0.98, 0.98)
    raw = OUT + name + '.f32'
    y.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', raw,
                    '-ac', '2', '-c:a', 'pcm_s16le', OUT + name + '.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + name + '.wav', '-c:a', 'libmp3lame', '-b:a', '192k',
                    OUT + name + '.mp3'], check=True)
    os.remove(raw)
    json.dump(rows, open(OUT + name + '_rows.json', 'w'), indent=1)
    return rows, t

T = 'TR'
V1 = [
 (T,'P1',0.00,1.06,'"Hello everyone." (trainer greets)'),
 ('VO','V1-01','Intro: why BIM, the three things this session covers'),
 ('VO','V1-02','Non-BIM software: AutoCAD, 2D drafting, manual updates'),
 (T,'P1',844.02,853.36,'In AutoCAD you first build 2D drawings, then send to a 3D person for massing'),
 ('VO','V1-03','SketchUp: conceptual modelling, geometry only'),
 (T,'P1',322.70,333.54,'Key non-BIM tools: AutoCAD, SketchUp, Rhino, 3ds Max'),
 ('VO','V1-04','Lumion and V-Ray for visualisation'),
 (T,'P1',1802.39,1836.92,'High-fidelity rendering (3ds Max) for marketing and approvals'),
 ('VO','V1-05','Photoshop and Excel'),
 ('VO','V1-06','Traditional coordination: email, WhatsApp, Drive, MS Project, overlays'),
 (T,'P1',1325.56,1334.36,'Architects used to print transmittals and log drawing numbers in Excel'),
 ('VO','V1-07','These tools create gaps; BIM is a data-rich digital representation'),
 (T,'P1',58.58,322.70,'AutoCAD lines vs Revit walls, car diagnostics analogy, ceiling-light FM lookup, BIM vs non-BIM definitions, CDE'),
 ('VO','V1-08','One model, many outputs; key BIM software; Revit intro'),
 (T,'P1',910.30,973.66,'Revit: 80-90% of projects, one file for everything, section in 30 s vs 4-5 hours'),
 ('VO','V1-09','Revit across architecture, structure and MEP; views and schedules update'),
 (T,'P1',360.18,510.88,'Non-BIM outcome vs coordinated model; ramp clear-height example; MEP engineers seeing the space in 3D'),
 ('VO','V1-10','Navisworks brings discipline models together'),
 (T,'P1',662.00,692.52,'Clash examples: pipes under a staircase, pipe vs column'),
 (T,'P1',1246.17,1296.38,'Navisworks: clash detection, federated model, fix in the model not on site'),
 ('VO','V1-11','ACC (with Forma Data Management / Design Collaboration names)'),
 (T,'P1',1011.04,1153.74,'One platform: live model, column change shared, plans/sections/schedules from model, early clash checks, quantities, tag and notify'),
 ('VO','V1-12','Twinmotion, core curriculum, Architecture pathway'),
 (T,'P1',1736.78,1801.38,'Real-time rendering: Enscape, Twinmotion, Lumion, D5; client walkthrough (EXE) and VR'),
 (T,'P1',1419.88,1430.40,'Productivity stack intro'),
 # cut 21 Dec: source 1430.40-1438.50, "the same way that I talked about Dynamo..." (Dynamo is only in Video 2)
 (T,'P1',1438.50,1478.24,'DiRoots, 120 sheets in 10 minutes'),
 (T,'P1',1502.12,1516.66,'Model Checker for quality checks'),
 ('VO','V1-13','Glyph AI, Plannerly, Trimble Connect'),
 ('VO','V1-14','Traditional project vs the same project in BIM'),
 (T,'P1',734.52,762.04,'Non-BIM stops at construction documents; BIM serves the whole life cycle'),
 (T,'P1',1841.68,1914.22,'Takeaways: BIM embeds data, CDE = single source of truth (Uber/Ola analogy), non-BIM tools still essential'),
 ('VO','V1-15','How you will learn these tools: five phases'),
 (T,'P2',6.80,54.56,'Phase 1: Revit fundamentals, site coordinates; Phase 2: coordinated BIM projects in Revit'),
 ('VO','V1-16','Phase 2: EF-Tools'),
 (T,'P2',76.84,230.08,'Phase 3: documentation, Model Checker, DiRoots One / ProSheets; Phase 4: Navisworks, Forma Data Management, Design Collaboration, Model Coordination'),
 (T,'P2',260.22,266.66,'"That\'s the purpose of Model Coordination. This is what we have in Phase 4."'),
 ('VO','V1-17','Phase 5 capstone: Revit, Navisworks, Twinmotion'),
 ('VO','V1-18','Summary of the tools + teaser for Part 2'),
 (T,'P1',2012.34,2012.98,'"Thank you so much."'),
]
V2 = [
 (T,'P1',0.00,1.06,'"Hello everyone." (trainer greets)'),
 ('VO','V2-01','Intro: beyond the core curriculum, specialised roles'),
 ('VO','V2-02','ETABS and STAAD.Pro'),
 (T,'P1',1159.94,1169.68,'ETABS and STAAD Pro: once the structural model is ready you still need to run analysis'),
 (T,'P1',995.08,1008.46,'Tekla Structures: mainly steel, fabrication-ready outputs'),
 ('VO','V2-03','Tekla: detailed RC and steel models, drawings and schedules'),
 (T,'P1',984.82,995.08,'Civil 3D: horizontal BIM, tunnels, highways'),
 ('VO','V2-04','Civil 3D: alignments, corridors, terrain'),
 ('VO','V2-05','Primavera, Bexel Manager, 4D and 5D'),
 (T,'P1',1339.90,1411.72,'Synchro 4D with Primavera P6: 500 bags of cement, why 4D matters'),
 ('VO','V2-06','COBie explained'),
 (T,'P1',1528.92,1688.38,'COBie and IFC, the light example, Autodesk Tandem + IoT, well-structured handover lowers FM cost'),
 ('VO','V2-07','Automation: Dynamo'),
 (T,'P1',1189.74,1240.30,'Dynamo: door numbering from 3-4 days to 5 minutes'),
 (T,'P1',1478.24,1502.12,'pyRevit and EF-Tools: build your own custom tools'),
 (T,'P1',1933.56,1945.44,'AI in Revit today: e.g. Claude Code checking text overlaps in drawings'),
 ('VO','V2-08','Claude AI for Revit; Speckle'),
 ('VO','V2-09','Enscape: real-time rendering of Revit models'),
 (T,'P1',1750.90,1763.10,'Enscape runs as a plug-in; others as standalone apps; instant design feedback'),
 ('VO','V2-10','AgaCAD, Environment (landscape)'),
 ('VO','V2-11','Emerging tools: Autodesk Forma'),
 (T,'P1',774.64,888.54,'Forma suite, Site Design: sun/wind/noise analysis, links to Revit, quick massing options, AI coming'),
 (T,'P1',1914.22,1932.40,'Industry moving toward data; AI in every stage via Forma and Revit'),
 ('VO','V2-12','xFigura, ChatGPT, Midjourney'),
 ('VO','V2-13','Software by domain: Architecture, Civil/Structural, MEP'),
 ('VO','V2-14','3D, 4D, 5D, 6D BIM'),
 ('VO','V2-15','Closing summary'),
 (T,'P1',1945.44,1983.16,'The right tool depends on the stage: Rhino for concept, Revit across all stages'),
 (T,'P1',2012.34,2012.98,'"Thank you so much."'),
]
if __name__ == '__main__':
    for n, s in (('Video1_Understanding_NonBIM_and_BIM_Software', V1), ('Video2_Advanced_BIM_and_Industry_Software', V2)):
        rows, t = build(n, s)
        print(n, round(t / 60, 2), 'min')
