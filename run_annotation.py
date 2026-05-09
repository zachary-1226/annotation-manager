#!/usr/bin/env python
import os
import sys

# 兼容性 Monkey Patch：解决 Python 3.10+ 中无法从 collections 导入 Iterator/Mapping 的问题
import collections
try:
    from collections.abc import Iterator, Mapping, MutableMapping, Sequence, MutableSequence
    collections.Iterator = Iterator
    collections.Mapping = Mapping
    collections.MutableMapping = MutableMapping
    collections.Sequence = Sequence
    collections.MutableSequence = MutableSequence
except ImportError:
    pass


if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "annotation_core.settings")
    
    # 终端输出本地化
    if len(sys.argv) > 1 and sys.argv[1] == "runserver":
        print("Zachary 的本地服务已启动，一切正常...")

    try:
        from django.core.management import execute_from_command_line
    except ImportError:
        try:
            import django
        except ImportError:
            raise ImportError(
                "Couldn't import Django. Are you sure it's installed and "
                "available on your PYTHONPATH environment variable? Did you "
                "forget to activate a virtual environment?"
            )
        raise
    execute_from_command_line(sys.argv)
