# Selection — Lock the Character, Lock the Look

## Candidate A — Kira Vale (984 chars)

```
LOCK FORMULA - Kira Vale, 22, neon courier
1 REF: Sheet front/side/back, neutral+smile. Anchors: heart face, amber eyes, scar L brow, black bob+teal undercut, 1:7 slim. Palette #FF4D6D #00C2A8 #111827. Outfit: red cropped jacket, white tee, black cargo, white sneakers, teal satchel.
2 SHOT: [Kira+anchors][ACTION][CAMERA 35mm medium push-in][LIGHT soft key+neon rim][STYLE anime-3D 24fps] NEG: extra fingers, face drift, text, blur.
3 CONTINUITY: Seed 4217 fixed; ref R1 first; LoRA kira_v3 0.8; lock outfit/prop/background plate per arc; match axis/eyeline; cut on action, 6f dissolve=time jump.
4 SOUND: Voice bright alto, fast, slight rasp. Dialogue <=12 words/shot, beat /; lip-sync phoneme+jaw check. Ambience rain -18dB; music synth 100BPM -14dB; SFX on contact.
5 QC: Upscale 2x 1080p; interpolate 48fps if judder; deflicker, fix hands/eyes at 200%. Export H.264 1080p 20Mbps sRGB AAC 48kHz.
6 FIX: Drift>LoRA 0.9, denoise-0.1; Mouth off>shorten line; Flicker>lock light/seed.
```

## Candidate B — Milo Chen (991 chars)

```
LOCK FORMULA - Milo Chen, 68, clockmaker
1 REF: Sheet front/side/back, neutral+grin. Anchors: square face, grey eyes, white brows, silver buzz+beard, 1:6 stocky. Palette #8B5E34 #2F5233 #F2E8CF. Outfit: brown tweed vest, cream shirt, brass goggles, leather apron, watch.
2 SHOT: [Milo+anchors][ACTION][CAMERA 50mm close-up locked][LIGHT warm window key][STYLE painterly realism 24fps] NEG: young face, extra fingers, modern clothes, blur.
3 CONTINUITY: Seed 9031 fixed; ref M1 first; adapter milo_v2 0.75; lock vest/watch/workshop plate; keep screen direction; cut on tick, 12f fade=day change.
4 SOUND: Voice warm baritone, slow. Dialogue <=10 words/shot, pause ...; lip-sync viseme+beard check. Ambience ticks -20dB; music piano 72BPM -16dB; SFX gears on touch.
5 QC: Upscale 2x 1080p; interpolate only pan judder; deflicker, grain match, check hands 200%. Export H.264 1080p 18Mbps sRGB AAC 48kHz.
6 FIX: Looks young>adapter up, add wrinkles; Lip hidden>trim beard ref; Flicker>lock seed.
```

## Candidate C — Sana Iqbal (998 chars)

```
LOCK FORMULA - Sana Iqbal, 30, astronomer
1 REF: Sheet front/side/back, neutral+wonder. Anchors: oval face, brown eyes, black braid, mark R cheek, 1:7.5 athletic. Palette #E9C46A #264653 #C1440E. Outfit: sand parka, navy hijab, rust scarf, khaki pants, boots, telescope.
2 SHOT: [Sana+anchors][ACTION][CAMERA 24mm pan][LIGHT golden hour+star fill][STYLE cinematic semi-real 24fps] NEG: outfit change, face drift, extra fingers.
3 CONTINUITY: Seed 1777 fixed; ref S1 first; LoRA sana_v1 0.85; lock parka/telescope/dune plate; match star map; cut on gaze, 18f dissolve=night pass.
4 SOUND: Voice calm mezzo, measured. Dialogue <=11 words/shot, breath marks; lip-sync phoneme front+profile. Ambience wind -19dB; music oud 80BPM -15dB; SFX cloth/sand on move.
5 QC: Upscale 2x, deliver 1080p; interpolate slow pans only; deflicker stars, denoise sky, check hands 200%. Export H.264 1080p 20Mbps sRGB AAC 48kHz.
6 FIX: Scarf shifts>palette lock, LoRA 0.9; Mouth off>split line; Sky flicker>freeze plate.
```

## Comparison (5 = strongest)

| Candidate | Character consistency | Sound and lip-sync | Visual quality | Reusability | Clarity | Total |
|---|---|---|---|---|---|---|
| A Kira Vale | 5 | 5 | 5 | 5 | 5 | 25 |
| B Milo Chen | 4 | 4 | 4 | 4 | 4 | 20 |
| C Sana Iqbal | 4 | 4 | 4 | 3 | 4 | 19 |

## Winner

Candidate A — Kira Vale.

Selection reason: A wins because its anchors, fixed seed/LoRA, and per-shot sound/QC defaults are the most concrete, transferable, and checkable across any scene.
