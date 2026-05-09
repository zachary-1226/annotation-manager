"""
WSGI config for annotation_core project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/1.10/howto/deployment/wsgi/
"""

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

import os


from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "annotation_core.settings")

application = get_wsgi_application()
