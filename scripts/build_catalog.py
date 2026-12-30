from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atlaslib import write_catalog
if __name__=='__main__':
    index=write_catalog()
    print(f"Indexed {index['stats']['artifacts']:,} artifacts across {index['stats']['providers']} provider groups.")
