#!/usr/bin/env python3
"""Launch the compiled MIDXEMPIRE terminal in Termux."""
import os
import sys

os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
try:
    from midx_guard import verify, ensure_requirements
    verify()
    ensure_requirements()
    import midx_app
    if hasattr(midx_app, 'main') and callable(midx_app.main):
        raise SystemExit(midx_app.main())
except KeyboardInterrupt:
    print('\n  Stopped.')
    raise SystemExit(130)
except Exception as exc:
    print('  Startup error: ' + str(exc), file=sys.stderr)
    raise SystemExit(1)
