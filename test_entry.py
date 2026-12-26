from pathlib import Path

artwork = Path(__file__).parent / 'artwork.jpg'
assert artwork.exists()
assert artwork.stat().st_size > 0
print('OK')
