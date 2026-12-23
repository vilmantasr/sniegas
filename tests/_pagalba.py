"""Bendri pagalbiniai įrankiai Sniego modulių testams (*_testas.py) – 13.53, iš „Gemini“ testų.

Pakeičia Windows API (ir windll, ir WinDLL, ir winreg) netikrais objektais, todėl testai vienodai veikia
tiek Windows, tiek Linux aplinkoje."""
import ctypes
import re
import importlib.machinery
import importlib.util
import sys
from unittest import mock


def uzkrauti(byla=None):
    """Užkrauna Sniegas.pyw su suklastotu Windows API ir grąžina modulį."""
    ctypes.windll = mock.MagicMock()
    ctypes.WinDLL = mock.MagicMock()
    sys.modules["winreg"] = mock.MagicMock()
    ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
    kelias = byla or sys.argv[1]
    spec = importlib.util.spec_from_file_location("sn", kelias, loader=importlib.machinery.SourceFileLoader("sn", kelias))
    sn = importlib.util.module_from_spec(spec)
    sys.modules["sn"] = sn
    spec.loader.exec_module(sn)
    return sn


class Tikrintojas:
    """Paprastas patikrinimų rinkiklis su „praėjo/iš viso“ santrauka."""

    def __init__(self):
        self.rez = []

    def tikrinti(self, pav, sal, info=""):
        self.rez.append(bool(sal))
        print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))

    def baigti(self):
        print(f"{sum(self.rez)}/{len(self.rez)}")
        sys.exit(0 if all(self.rez) else 1)


def baze(sn):
    """Grąžina lengvą Sniegas poklasį, kuriame nenustatyti atributai tampa MagicMock."""
    class _B(sn.Sniegas):
        def __init__(self, **kw):
            self.n = sn.numatytieji()
            for k, v in kw.items():
                setattr(self, k, v)

        def __getattr__(self, k):
            if k.startswith("__"):
                raise AttributeError(k)
            m = mock.MagicMock(name=k)
            object.__setattr__(self, k, m)
            return m
    return _B


def baigti_pagal(r):
    """15.34: gaubtuvo išėjimo kodas – pagal scenarijaus paskutinį „praėjo/iš viso“ (krentančią patikrą matyti ir
    leidžiant vieną testą atskirai)."""
    rez = re.findall(r"^(\d+)/(\d+)\s*$", r.stdout, re.M)
    gerai = not r.returncode and rez and rez[-1][0] == rez[-1][1] != "0" and "  KLAIDA " not in r.stdout
    sys.exit(0 if gerai else 1)
