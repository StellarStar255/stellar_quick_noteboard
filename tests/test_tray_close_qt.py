"""Close button hides to the system tray; only quit_app really exits."""

import pytest
from PySide6.QtWidgets import QSystemTrayIcon

from noteboard.core.storage import NoteStore
from noteboard.ui.main_window import MainWindow


@pytest.fixture
def window(qtbot, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    store = NoteStore(str(tmp_path))
    store.ensure_notebooks_dir()
    w = MainWindow(store)
    qtbot.addWidget(w)
    return w


@pytest.mark.parametrize("system, expected", [
    ("Darwin", ""),
    ("Windows", "Quick Note Board"),
    ("Linux", "Quick Note Board"),
])
def test_tray_tooltip_after_language_switch(system, expected, monkeypatch, qapp,
                                            qtbot, tmp_path):
    monkeypatch.setattr("noteboard.ui.main_window.platform.system", lambda: system)
    monkeypatch.setattr(QSystemTrayIcon, "isSystemTrayAvailable", lambda: True)
    monkeypatch.setattr(QSystemTrayIcon, "show", lambda self: None)
    previous = qapp.quitOnLastWindowClosed()
    try:
        win = MainWindow(NoteStore(str(tmp_path)))
        qtbot.addWidget(win)
        assert win.tray.toolTip() == expected
        label = win.act_tray_show.text()
        win.switch_language()
        assert win.act_tray_show.text() != label
        assert win.tray.toolTip() == expected
        win.quit_app()
    finally:
        qapp.setQuitOnLastWindowClosed(previous)


def test_close_hides_when_tray_present(window):
    window.tray = object()  # offscreen has no real tray; presence is enough
    window.show()
    window.close()
    assert not window.isVisible()      # hidden to tray…
    assert not window._quitting if hasattr(window, "_quitting") else True


def test_quit_app_really_closes(window):
    window.tray = object()
    window.show()
    window.quit_app()
    assert window._quitting


def test_close_without_tray_quits_normally(window):
    window.tray = None
    window.show()
    assert window.close()  # accepted close event


def test_note_font_size_survives_restart(qtbot, tmp_path, monkeypatch):
    """A+/A- note size must survive a full restart AND a theme toggle —
    the window QSS font once reset the document's defaultFont."""
    monkeypatch.chdir(tmp_path)
    store = NoteStore(str(tmp_path))
    store.ensure_notebooks_dir()
    w = MainWindow(store)
    qtbot.addWidget(w)
    w.increase_font()
    w.increase_font()
    w.quit_app()

    w2 = MainWindow(NoteStore(str(tmp_path)))
    qtbot.addWidget(w2)
    assert w2.cfg["font_size"] == 16
    assert w2.marker_doc.document.defaultFont().pointSize() == 16
    w2.toggle_theme()
    assert w2.marker_doc.document.defaultFont().pointSize() == 16


@pytest.mark.parametrize("state", ["visible", "hidden"])
def test_tray_quit_stops_event_loop(tmp_path, state):
    # A real event loop in a separate process keeps quit() isolated from pytest.
    import os
    import subprocess
    import sys
    from pathlib import Path

    subprocess.run([sys.executable, "-c", """
import sys
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QSystemTrayIcon
from noteboard.core.storage import NoteStore
from noteboard.ui.main_window import MainWindow

app = QApplication([])
QSystemTrayIcon.isSystemTrayAvailable = lambda: True
QSystemTrayIcon.show = lambda self: None
store = NoteStore(sys.argv[1])
win = MainWindow(store)
win.show()
win.editor.insertPlainText("test note")
if sys.argv[2] == "hidden":
    win.close()
    assert not win.isVisible()
QTimer.singleShot(0, win.act_tray_quit.trigger)
QTimer.singleShot(2000, lambda: app.exit(9))
assert app.exec() == 0
assert win._quitting
assert store.load_note_text(win.current_notebook).strip() == "test note"
""", str(tmp_path), state], cwd=Path(__file__).resolve().parents[1],
                   env=dict(os.environ, QT_QPA_PLATFORM="offscreen"),
                   timeout=15, check=True)
