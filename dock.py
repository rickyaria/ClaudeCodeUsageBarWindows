"""Where on the taskbar our strips can sit without covering anything.

Shared by NetSpeedBar and AIUsageBar (identical copy in each folder).

Windows 11 draws the taskbar in XAML, so the weather button and the tray
icons have no window handles of their own; UI Automation is the only way to
learn where they are. The answer is the x (physical pixels) our widgets must
end before: the left edge of the Widgets/weather button, else the left edge
of the tray. The order on the bar is then

    [app icons] ... [NetSpeedBar] [AIUsageBar] [weather] [tray]

A background thread asks every POLL_S seconds, because the weather text and
the tray change width on their own; UI Automation calls can take tens of
milliseconds, which would stutter the Tk loop if done there.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import threading
import time

POLL_S = 1.5
GAP = 8                      # logical px between neighbours
AIUSAGE_TITLE = "AI Usage Bar"

user32 = ctypes.windll.user32
_FindWindowW = user32.FindWindowW
_FindWindowW.restype = wintypes.HWND
_FindWindowExW = user32.FindWindowExW
_FindWindowExW.restype = wintypes.HWND
_FindWindowExW.argtypes = [wintypes.HWND, wintypes.HWND, wintypes.LPCWSTR,
                           wintypes.LPCWSTR]

UIA_AutomationIdPropertyId = 30011
TreeScope_Descendants = 4


def _win_rect(hwnd):
    rect = wintypes.RECT()
    if hwnd and user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        return rect.left, rect.top, rect.right, rect.bottom
    return None


def tray_left():
    """Left edge of the notification area, from its (still real) window."""
    tray = _FindWindowW("Shell_TrayWnd", None)
    notify = _FindWindowExW(tray, None, "TrayNotifyWnd", None) if tray else None
    rect = _win_rect(notify)
    return rect[0] if rect and rect[2] > rect[0] else None


class _Uia:
    def __init__(self):
        import comtypes
        import comtypes.client
        comtypes.CoInitialize()
        comtypes.client.GetModule("UIAutomationCore.dll")
        from comtypes.gen import UIAutomationClient as uia
        self.uia = uia
        self.auto = comtypes.client.CreateObject(
            uia.CUIAutomation, interface=uia.IUIAutomation)
        self.cond = self.auto.CreatePropertyCondition(
            UIA_AutomationIdPropertyId, "WidgetsButton")

    def widgets_left(self):
        tray = _FindWindowW("Shell_TrayWnd", None)
        if not tray:
            return None
        root = self.auto.ElementFromHandle(tray)
        button = root.FindFirst(TreeScope_Descendants, self.cond)
        if not button:
            return None
        r = button.CurrentBoundingRectangle
        if r.right - r.left <= 0:
            return None
        return r.left


class Dock:
    """`edge` is the x our rightmost widget must end before, or None."""

    def __init__(self):
        self.edge = None
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self):
        uia = None
        while True:
            edge = None
            try:
                if uia is None:
                    uia = _Uia()
                edge = uia.widgets_left()
            except Exception:
                uia = None          # explorer restarted, or no comtypes
            if edge is None:
                try:
                    edge = tray_left()
                except Exception:
                    edge = None
            self.edge = edge
            time.sleep(POLL_S)


def aiusage_strip_rect():
    """Rect of AIUsageBar's strip on the taskbar, if it is showing.

    Both its windows carry the same title; the strip is the visible one
    sitting inside the taskbar band (the panel pops up above it).
    """
    tray = _win_rect(_FindWindowW("Shell_TrayWnd", None))
    found = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def visit(hwnd, _):
        if user32.IsWindowVisible(hwnd):
            title = ctypes.create_unicode_buffer(32)
            user32.GetWindowTextW(hwnd, title, 32)
            if title.value == AIUSAGE_TITLE:
                rect = _win_rect(hwnd)
                if rect and (tray is None or rect[1] >= tray[1] - 4):
                    found.append(rect)
        return True

    user32.EnumWindows(visit, 0)
    return found[0] if found else None
