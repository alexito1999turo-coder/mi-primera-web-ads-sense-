"""Versión de TikTok: el mismo reel con su portada fija 0,5 s al final.
TikTok solo acepta como portada un fotograma del vídeo.
Uso: python3 publicar/tiktok.py <id> <salida.mp4>  → imprime video_cover_timestamp_ms"""
import json, pathlib, subprocess, sys
D = pathlib.Path(__file__).parent
i, out = sys.argv[1:3]
v, p = D / f'{i}.mp4', D / f'{i}-portada.jpg'
info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration,r_frame_rate', '-of', 'json', v]))
s = next(x for x in info['streams'] if x['codec_type'] == 'video')
fps, dur = s['r_frame_rate'], float(s['duration'])
f = (f'[0:v]fps={fps},format=yuv420p,setsar=1[a];[1:v]scale=1080:1920:out_color_matrix=bt709:out_range=tv,fps={fps},format=yuv420p,setsar=1[b];'
     f'[a][b]concat=n=2:v=1:a=0[v];[0:a]apad=whole_dur={dur + .5}[s]')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', v, '-loop', '1', '-t', '0.5', '-i', p, '-filter_complex', f,
    '-map', '[v]', '-map', '[s]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709',
    '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur + .5), '-movflags', '+faststart', out])
print(int((dur + .25) * 1000))
