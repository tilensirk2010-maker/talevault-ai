import subprocess,sys
# pick.py film f idx...: times of the n-th shots
n,f,*ix=sys.argv[1:];T=subprocess.run(['python3','shots.py',n,f],capture_output=True,text=True).stdout.split();print(*[T[int(i)] for i in ix])
