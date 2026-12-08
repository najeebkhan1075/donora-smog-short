# Donora Killer Smog - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,142,494 samples = 65.469 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.7 LU, max momentary -8.8 LUFS, max short-term -12.3 LUFS
- Stems: voice -13.7 LUFS, music -24.1 LUFS, sfx -35.0 LUFS (voice gain +5.70 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 6.10 dB, active (>0.1 dB) on 19.24 % of samples, >0.5 dB on 9.11 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.2 LUFS
  Loudness range:
    LRA:         2.7 LU
    Threshold: -34.2 LUFS
    LRA low:   -15.5 LUFS
    LRA high:  -12.8 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-4.58 | -12.9 | -22.4 | -38.1 | -22.3 | 9.5 | 8.0 | 3.9 |
| setting | 4.58-13.93 | -13.5 | -24.0 | -30.3 | -23.2 | 9.7 | 9.0 | 4.4 |
| action | 13.93-37.96 | -13.6 | -23.6 | -35.9 | -23.3 | 9.7 | 9.9 | 2.9 |
| loss (dropout) | 37.96-42.75 | -14.7 | -43.7 | -39.8 | -39.7 | 25.0 | 22.6 | 18.7 |
| return | 42.75-46.22 | -13.9 | -25.9 | -31.0 | -25.0 | 11.1 | 11.2 | 5.5 |
| bowl | 46.22-51.42 | -13.5 | -25.0 | -34.3 | -24.5 | 11.0 | 9.4 | 4.3 |
| consequence | 51.42-61.12 | -14.4 | -24.9 | -40.6 | -24.7 | 10.4 | 10.1 | 5.5 |
| callback | 61.12-65.47 | -14.0 | -25.4 | -37.6 | -25.1 | 11.1 | 10.6 | 6.6 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.7, setting -7.8, action -8.9, return -8.9, bowl -8.5, consequence -9.3, callback -9.7, dropout -8.9.

Rides (music only, dB): 4.05-4.55 s -3.0, 64.55-65.05 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare under the yellow fog |
| 4.65 | 140 | setting: light march for proud Donora, full band as the mills pour fumes |
| 14.05 | 422 | action marches: inversion and hills, vanished streets, parade/football, oxygen door to door |
| 37.96 | 1139 | DEAD STOP on 'Twenty people died.' - music silent through the loss, respectful |
| 42.85 | 1286 | warm return: pad + vibes as rain washes the poisoned air away |
| 46.35 | 1390 | analogy: music-box theme over the soup-pot lid |
| 51.55 | 1546 | consequence: soft march + whistlers for investigators house by house, then clean-air laws |
| 61.25 | 1838 | callback: museum today, relaxed swung version, vibes, walking pizzicato bass, brushes |
| 64.85 | 1945 | final Bb chord on 'clean air started here', rings out to the end |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.7 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_town (bed, integrated) | valley town air: breeze, birds, river (hook-setting-mills) | -29 | -29.0 | -42.7 | +0.00 |
| 2 | 0.920 | 27.6 | fog_bell | distant town bell in the yellow fog (hook) | -10 | -16.0 | -29.7 | +0.00 |
| 3 | 4.577 | 137.3 | town_murmur | proud mill-town murmur beside the river | -10 | -16.0 | -29.9 | +0.00 |
| 4 | 9.639 | 289.2 | mill_clank | mills pour fumes: furnace clank + rattle | -7 | -13.0 | -26.7 | +0.00 |
| 5 | 14.410 | 432.3 | wind_stops | wind stops: whoosh dying away into stillness | -8 | -14.0 | -27.7 | +0.00 |
| 6 | 21.090 | 632.7 | street_murmur | streets vanish: hushed worried murmur in smog | -13 | -19.0 | -33.1 | +0.00 |
| 7 | 26.923 | 807.7 | parade_steps | children march in the Halloween parade: soft steps | -13 | -19.0 | -32.7 | +0.00 |
| 8 | 27.473 | 824.2 | parade_step | parade step 2/3 | -13 | -19.0 | -32.7 | +0.20 |
| 9 | 28.023 | 840.7 | parade_step | parade step 3/3 | -13 | -19.0 | -32.7 | +0.00 |
| 10 | 28.660 | 859.8 | football_bounce | football game in the gloom: ball bounce + soft thud | -9 | -15.0 | -28.7 | +0.00 |
| 11 | 30.431 | 912.9 | door_knock | doctors and firefighters door to door: knock + steps | -9 | -15.0 | -28.7 | +0.00 |
| 12 | 33.370 | 1001.1 | oxygen_clink | oxygen tanks: brass clink | -10 | -16.0 | -29.7 | +0.00 |
| 13 | 35.685 | 1070.6 | car_creep | car creeps through thick fog: low rumble + soft clank | -9 | -15.0 | -28.7 | +0.00 |
| 14 | 37.961 | 1138.8 | amb_quiet (bed, integrated) | quiet still air through the loss (respectful, very low) | -26 | -26.0 | -39.7 | +0.00 |
| 15 | 42.754 | 1282.6 | amb_town2 (bed, integrated) | town air returns with rain, analogy, laws, museum | -30 | -30.0 | -43.7 | +0.00 |
| 16 | 44.015 | 1320.5 | rain_arrives | rain finally arrives: splash + water wash | -6 | -12.0 | -25.7 | +0.00 |
| 17 | 46.219 | 1386.6 | pot_steam | soup pot steam under the lid: breathy hiss | -11 | -17.0 | -30.7 | +0.00 |
| 18 | 48.460 | 1453.8 | lid_settles | soup-pot lid settles: metal clank + seal creak | -8 | -14.0 | -27.7 | +0.00 |
| 19 | 51.424 | 1542.7 | invest_steps | investigators house by house: steps + clipboard tap | -12 | -18.0 | -31.7 | +0.00 |
| 20 | 59.410 | 1782.3 | clean_air_chime | Clean Air Act: quiet brass chimes | -11 | -17.0 | -30.7 | +0.00 |
| 21 | 61.119 | 1833.6 | museum_steps | museum today: quiet steps on the porch | -16 | -22.0 | -35.7 | +0.00 |
| 22 | 61.919 | 1857.6 | museum_step | museum step 2/3 | -16 | -22.0 | -35.7 | +0.20 |
| 23 | 62.719 | 1881.6 | museum_step | museum step 3/3 | -16 | -22.0 | -35.7 | +0.00 |
| 24 | 64.569 | 1937.1 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.7 | +0.30 |
