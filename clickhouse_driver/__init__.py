
from .client import Client
from .dbapi import connect


VERSION = (0, 2, 11)
# Panargus fork: adds free-threaded (CPython 3.14t / PEP 703) support so the
# compiled extensions do not re-enable the GIL on import. Local build tag.
__version__ = '.'.join(str(x) for x in VERSION) + '+panargus.ft'

__all__ = ['Client', 'connect']
