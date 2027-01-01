import json,gzip,struct,sys
def load(f):
    d=gzip.decompress(open(f,'rb').read()); n=struct.unpack('<I',d[4:8])[0]; return d[:4],json.loads(d[8:8+n]),d[8+n:]
