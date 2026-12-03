#!/usr/bin/env python3
"""跑全部单元测试（无 pytest 依赖）。"""
import sys, os, traceback
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))

import test_security
import test_pipeline
import test_warp_sub

MODULES = [test_security, test_pipeline, test_warp_sub]

total = passed = 0
failures = []
for mod in MODULES:
    for name in sorted(dir(mod)):
        if not name.startswith('test_'):
            continue
        total += 1
        try:
            getattr(mod, name)()
            passed += 1
            print(f"  PASS {mod.__name__}.{name}")
        except Exception as e:
            failures.append((f"{mod.__name__}.{name}", str(e)))
            print(f"  FAIL {mod.__name__}.{name}: {e}")

print(f"\n{passed}/{total} 通过")
if failures:
    for n, r in failures:
        print(f"  - {n}: {r}")
    sys.exit(1)
