#!/usr/bin/env python3
"""ffmpeg-video-metadata-extractor"""
import argparse, csv, json, shutil, subprocess

def require(x):
    if shutil.which(x) is None: raise SystemExit(f'Missing required binary: {x}')

def main():
    p=argparse.ArgumentParser(description='Extract metadata to JSON or CSV')
    p.add_argument('--input', required=True)
    p.add_argument('--csv')
    a=p.parse_args(); require('ffprobe')
    out=subprocess.check_output(['ffprobe','-v','error','-show_entries','format:stream','-of','json',a.input], text=True)
    data=json.loads(out)
    print(json.dumps(data, indent=2))
    if a.csv:
        with open(a.csv,'w',newline='') as f:
            w=csv.writer(f); w.writerow(['codec_type','codec_name','width','height','bit_rate'])
            for s in data.get('streams',[]): w.writerow([s.get('codec_type'),s.get('codec_name'),s.get('width'),s.get('height'),s.get('bit_rate')])
if __name__ == '__main__': main()
