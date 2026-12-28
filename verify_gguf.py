from pathlib import Path
from export_gguf import verify
import argparse
p=argparse.ArgumentParser(description="Read and validate HOYA GGUF v3 header, metadata, tensor table, offsets and alignment.")
p.add_argument("path",nargs="?",default="release/HOYA_110Y4-1/HOYA_110Y4-1.gguf")
a=p.parse_args()
verify(Path(a.path))
