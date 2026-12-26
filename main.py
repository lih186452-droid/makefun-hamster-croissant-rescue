import os
from pathlib import Path

source = Path(__file__).parent / 'artwork.jpg'
assert source.is_file()
assert source.stat().st_size > 0
output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.png').write_bytes(source.read_bytes())
