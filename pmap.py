#!/usr/bin/env python3
"""pmap - Parallel map over stdin. Zero deps."""
import sys,subprocess,concurrent.futures
def run(line):
    cmd=sys.argv[1].replace('{}',line.strip())
    r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
    return r.stdout.strip()
def main():
    if len(sys.argv)<2:print('Usage: echo lines | pmap.py "cmd {}"');sys.exit(1)
    workers=int(sys.argv[2]) if len(sys.argv)>2 else 4
    lines=sys.stdin.readlines()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for result in ex.map(run,lines):
            if result:print(result)
if __name__=='__main__':main()
