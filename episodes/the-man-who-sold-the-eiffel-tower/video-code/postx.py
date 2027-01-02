import postf,glob,os,sys
w=int(sys.argv[1]);os.makedirs('G/fxj',exist_ok=True)
for f in sorted(glob.glob('G/fx/*.png')):
    i=int(os.path.basename(f)[:4])
    if i%4==w:postf.go(f,f'G/fxj/{i:04d}.jpg',3+i%3)
