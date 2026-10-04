"""Fallout 4 furrifier — distributes furry races across NPCs by class.

Unlike Skyrim (≈1:1 vanilla→furry race mapping), FO4 has essentially one
playable race (HumanRace), so furry races are distributed across NPC *classes*
by weight. See PLAN_FO4_SCHEME.md for the configuration format.
"""

import os

# Must run before anything imports numpy. OpenBLAS commits a buffer per thread
# at import, one thread per core: ~780 MB per process on a 32-core box, paid
# again by every facegen worker (16 workers = ~12 GB) for BLAS work that is a
# few 4x4 matrix products. This package is imported first in the parent and in
# each spawned worker, so this covers both. setdefault leaves a user's own
# setting alone.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

# major.minor.patch, edited by hand. The build number is a separate
# counter (build_number.json -> build_info.BUILD); it is deliberately not
# part of this string. See build_info.py.
__version__ = "1.2.1"
