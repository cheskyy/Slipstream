"""Menyusun 43 potongan gambar dan satu trek stereo di Blender 5.3."""
from pathlib import Path
import bpy,sys,os
r=Path(__file__).resolve().parents[1];s=r/'Sunting'
bpy.ops.wm.read_factory_settings(app_template='Video_Editing')
bpy.context.preferences.filepaths.save_version=0
scene=bpy.context.scene;scene.name='SLIPSTREAM • Revisi 31'
if scene.sequence_editor:scene.sequence_editor_clear()
ed=scene.sequence_editor_create()
out=scene.render;out.resolution_x=1280;out.resolution_y=720;out.resolution_percentage=100
out.fps=25;out.fps_base=1.;out.use_sequencer=True;out.use_compositing=False
scene.frame_start=1;scene.frame_end=2734;scene.sync_mode='AUDIO_SYNC'
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0.;scene.view_settings.gamma=1.;scene.sequencer_colorspace_settings.name='sRGB'
if hasattr(out,'media_type'):out.media_type='VIDEO'
out.image_settings.file_format='FFMPEG';out.ffmpeg.format='MPEG4';out.ffmpeg.codec='H264';out.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
out.ffmpeg.audio_codec='AAC';out.ffmpeg.audio_bitrate=256;out.ffmpeg.audio_mixrate=44100;out.ffmpeg.audio_channels='STEREO';out.filepath='//Ekspor/SLIPSTREAM-31-'
def rel(f):return '//'+str(f.relative_to(r)).replace(chr(92),'/')
parts=[('01-Bengkel',1),('02-Kontak',230),('03-Setir',310),('04-06-Final-Project',359),('07-Slipstream',589),('08-Drift',653),('09-Kilat',751),('10-Hangar',798),('11-Arus',894),('12-Kota',950)]
starts=[1037,1097,1163,1213,1278,1311,1334,1374,1458,1488,1563,1594,1646,1687,1761,1800,1845,1922,1958,1995,2049,2089,2104,2118,2149,2197,2240,2269,2291,2331,2384,2462,2496]
parts.extend([('C%02d'%i,f)for i,f in enumerate(starts,1)])
for (name,f),(_,g)in zip(parts,parts[1:]+[('',2735)]):
    path=s/(name+'.mp4')
    a=ed.strips.new_movie(name,str(path),channel=2,frame_start=f)
    assert a.frame_final_duration==g-f,(name,a.frame_final_duration,g-f)
    a.filepath=rel(path);a.select=False;a.blend_type='REPLACE';a.color_tag='COLOR_04' if f<1037 else 'COLOR_05' if f<2118 else 'COLOR_01'
track=r/'Audio'/'SLIPSTREAM-31.m4a'
b=ed.strips.new_sound('Mix SLIPSTREAM V31',str(track),channel=1,frame_start=1);b.sound.filepath=rel(track);b.volume=1.;b.show_waveform=True;b.frame_final_duration=2734;b.select=False
ed.channels[1].name='Audio film';ed.channels[2].name='Video 25 fps'
for frame,label in [(1,'Garasi'),(230,'Mesin'),(395,'Redup'),(407,'Final Project'),(457,'Kembali'),(798,'Kabin'),(894,'Lampu kota'),(1060,'01 Simpang • tekstur 8K'),(1099,'Lensa tertutup'),(1213,'Patroli melambat'),(1240,'Tampak belakang'),(1277,'Di depan zebra'),(1305,'02 WALK'),(1334,'Dudukan lurus'),(1347,'03 Sirene'),(1404,'04 Drift patroli'),(1412,'BMW menyalip'),(1483,'05 SUV'),(1769,'06 Menyalip'),(1827,'07 Trotoar'),(1864,'08 Tikungan'),(1972,'09 CHEL'),(2099,'Ban terkunci'),(2110,'Patroli menyamping'),(2118,'Masuk drift'),(2134,'10 Tahan drift'),(2143,'Kontra kemudi'),(2174,'11 Gerak lambat'),(2181,'11 Celah'),(2269,'12 Putaran'),(2277,'Tumbukan'),(2291,'Ledakan'),(2331,'Menjauh'),(2384,'Boulevard'),(2462,'Sorot terakhir'),(2495,'Lampu'),(2497,'Judul'),(2550,'Jun 008 • Chelsea 010'),(2598,'Perangkat'),(2650,'Terima kasih')]:
    scene.timeline_markers.new(label,frame=frame)
scene.frame_set(1)
target=r/'Sunting-31.blend'
if target.exists():
    raise FileExistsError('Simpan berkas lama di lokasi lain sebelum membuat ulang linimasa.')
bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,relative_remap=False)
print('TIMELINE',len(parts),len(ed.strips),scene.frame_end,flush=True)
