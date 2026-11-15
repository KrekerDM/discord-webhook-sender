from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QGraphicsOpacityEffect
from PySide6.QtCore import QPropertyAnimation

from app.theme import Colors
from app.utils import truncate

_MAX_TOAST_LEN = 220

# Only an error takes the colour; the rest differ by what they say.
_KIND_STYLES = {
    "success": (Colors.HAIRLINE, Colors.TEXT),
    "error": (Colors.ACCENT, Colors.ACCENT),
    "info": (Colors.HAIRLINE, Colors.TEXT),
    "warning": (Colors.TEXT, Colors.TEXT),
}


class Toast(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setVisible(False)
        self.setMinimumHeight(44)
        self.setStyleSheet(f"background-color: {Colors.RAISED};")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 10, 8, 10)
        layout.setSpacing(10)

        self._text = QLabel()
        self._text.setWordWrap(True)
        self._text.setTextFormat(Qt.PlainText)
        self._text.setStyleSheet("background: transparent; font-size: 15px;")
        layout.addWidget(self._text, 1)

        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 24)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet(f"background: transparent; border: none; padding: 0; font-size: 13px; color: {Colors.TEXT_SOFT};")
        close_btn.clicked.connect(self.hide_toast)
        layout.addWidget(close_btn, 0, Qt.AlignTop)

        self._opacity = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self._opacity)
        self._opacity.setOpacity(1.0)
        self._anim = QPropertyAnimation(self._opacity, b"opacity")
        self._anim.setDuration(300)

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.hide_toast)

    def show_message(self, text: str, kind: str = "info", duration_ms: int = 4500) -> None:
        edge, fg = _KIND_STYLES.get(kind, _KIND_STYLES["info"])
        self.setStyleSheet(f"Toast {{ background-color: {Colors.RAISED}; border: 1px solid {edge}; }}")
        self._text.setStyleSheet(f"background: transparent; color: {fg}; font-size: 15px;")
        self._text.setText(truncate(text, _MAX_TOAST_LEN))
        self._opacity.setOpacity(1.0)
        self.setVisible(True)
        self._timer.stop()
        if duration_ms > 0:
            self._timer.start(duration_ms)

    def hide_toast(self) -> None:
        self._timer.stop()
        self.setVisible(False)
