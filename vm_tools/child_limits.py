"""Linux subprocess entrypoint for fixed trusted tools, not an endpoint for the model."""
import os
import resource
import sys

resource.setrlimit(resource.RLIMIT_AS, (1_500_000_000, 1_500_000_000))
resource.setrlimit(resource.RLIMIT_CPU, (85, 90))
resource.setrlimit(resource.RLIMIT_FSIZE, (70_000_000, 70_000_000))
resource.setrlimit(resource.RLIMIT_NOFILE, (128, 128))
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
if len(sys.argv) < 2 or not os.path.isabs(sys.argv[1]):
    raise SystemExit("Expected absolute trusted executable")
os.execv(sys.argv[1], sys.argv[1:])
