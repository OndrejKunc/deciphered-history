import sys
sys.path.insert(0,'mzv-1944/long/pair')
from run import *
small('./bridge')
benchmark('./bridge',language_sample(Path('sk_snk-ud-dev.conllu')))
hypotheses('./bridge',True)
