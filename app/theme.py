class Colors:
    GROUND = "#14171B"
    PANE = "#1B1F24"
    RAISED = "#232830"
    HOVER = "#2B313A"
    HAIRLINE = "#2E343C"

    TEXT = "#E6E9EC"
    TEXT_SOFT = "#A8B0B8"
    TEXT_DIM = "#8D96A0"

    # The one colour: a deviation (an error, a limit reached, a destructive action).
    ACCENT = "#FF6B4A"
    ON_ACCENT = "#130603"
    # Hover on the light primary button; pure white jumps next to TEXT.
    LIFT = "#F4F6F8"

    FONT_FAMILY = '"Golos Text", "Segoe UI", sans-serif'
    FONT_FAMILY_MONO = '"PT Mono", Consolas, monospace'


def stylesheet() -> str:
    c = Colors
    return f"""
    * {{
        font-family: {c.FONT_FAMILY};
        outline: none;
    }}

    QWidget {{
        color: {c.TEXT};
        selection-background-color: {c.ACCENT};
        selection-color: {c.ON_ACCENT};
        font-size: 15px;
    }}

    QMainWindow, QDialog {{
        background-color: {c.GROUND};
    }}

    QToolTip {{
        background-color: {c.RAISED};
        color: {c.TEXT};
        border: 1px solid {c.HAIRLINE};
        padding: 6px 10px;
        font-size: 13px;
    }}

    QScrollArea {{
        border: none;
        background: transparent;
    }}
    QScrollArea > QWidget > QWidget {{
        background: transparent;
    }}

    QScrollBar:vertical {{
        background: transparent;
        width: 8px;
        margin: 0;
    }}
    QScrollBar::handle:vertical {{
        background: {c.HAIRLINE};
        min-height: 32px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {c.TEXT_DIM};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
        background: none;
    }}
    QScrollBar:horizontal {{
        background: transparent;
        height: 8px;
    }}
    QScrollBar::handle:horizontal {{
        background: {c.HAIRLINE};
        min-width: 32px;
    }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0px;
    }}

    QSplitter::handle {{
        background-color: {c.HAIRLINE};
        width: 1px;
    }}

    QLabel[class="section-title"] {{
        color: {c.TEXT};
        font-size: 15px;
        padding: 0;
    }}
    QLabel[class="field-label"] {{
        color: {c.TEXT_DIM};
        font-size: 13px;
    }}
    QLabel[class="hint"] {{
        color: {c.TEXT_DIM};
        font-size: 13px;
    }}
    QLabel[class="counter"] {{
        color: {c.TEXT_DIM};
        font-family: {c.FONT_FAMILY_MONO};
        font-size: 13px;
    }}
    QLabel[class="counter-warn"] {{
        color: {c.TEXT};
        font-family: {c.FONT_FAMILY_MONO};
        font-size: 13px;
    }}
    QLabel[class="counter-danger"] {{
        color: {c.ACCENT};
        font-family: {c.FONT_FAMILY_MONO};
        font-size: 13px;
    }}
    QLabel[class="app-title"] {{
        color: {c.TEXT};
        font-size: 18px;
    }}
    QLabel[class="app-sub"] {{
        color: {c.TEXT_SOFT};
        font-size: 13px;
    }}

    QFrame[class="divider"] {{
        background-color: {c.HAIRLINE};
        max-height: 1px;
        min-height: 1px;
        border: none;
    }}
    QFrame[class="card"] {{
        background-color: {c.PANE};
        border: none;
    }}
    QFrame[class="topbar"] {{
        background-color: {c.PANE};
        border-bottom: 1px solid {c.HAIRLINE};
    }}
    QFrame[class="statusbar"] {{
        background-color: {c.PANE};
        border-top: 1px solid {c.HAIRLINE};
    }}
    QFrame[class="navpanel"] {{
        background-color: {c.PANE};
        border-right: 1px solid {c.HAIRLINE};
    }}
    QFrame[class="sidebar"] {{
        background-color: {c.GROUND};
        border-right: 1px solid {c.HAIRLINE};
    }}
    QFrame[class="preview-panel"] {{
        background-color: #1a1c22;
    }}

    QLineEdit, QPlainTextEdit, QTextEdit {{
        background-color: {c.GROUND};
        color: {c.TEXT};
        border: 1px solid {c.HAIRLINE};
        padding: 8px 12px;
        font-size: 15px;
    }}
    QLineEdit:hover, QPlainTextEdit:hover {{
        border-color: {c.TEXT_DIM};
    }}
    QLineEdit:focus, QPlainTextEdit:focus, QTextEdit:focus {{
        border-color: {c.TEXT};
    }}
    QLineEdit:disabled, QPlainTextEdit:disabled {{
        color: {c.TEXT_DIM};
    }}
    QLineEdit[error="true"], QPlainTextEdit[error="true"] {{
        border-color: {c.ACCENT};
    }}

    QSpinBox {{
        background-color: {c.GROUND};
        border: 1px solid {c.HAIRLINE};
        padding: 6px 10px;
        color: {c.TEXT};
        font-family: {c.FONT_FAMILY_MONO};
    }}
    QSpinBox:focus {{ border-color: {c.TEXT}; }}

    QComboBox {{
        background-color: {c.GROUND};
        border: 1px solid {c.HAIRLINE};
        padding: 7px 12px;
        color: {c.TEXT};
        font-size: 15px;
    }}
    QComboBox:hover {{ border-color: {c.TEXT_DIM}; }}
    QComboBox:on {{ border-color: {c.TEXT}; }}
    QComboBox::drop-down {{ border: none; width: 26px; }}
    QComboBox QAbstractItemView {{
        background-color: {c.RAISED};
        color: {c.TEXT_SOFT};
        border: 1px solid {c.HAIRLINE};
        selection-background-color: {c.HOVER};
        selection-color: {c.TEXT};
        padding: 4px;
        outline: none;
    }}

    QCheckBox {{
        color: {c.TEXT};
        font-size: 15px;
        spacing: 10px;
    }}
    QCheckBox::indicator {{
        width: 16px;
        height: 16px;
        border: 1px solid {c.TEXT_DIM};
        background-color: transparent;
    }}
    QCheckBox::indicator:hover {{
        border-color: {c.TEXT};
    }}
    QCheckBox::indicator:checked {{
        border-color: {c.TEXT};
        background-color: {c.TEXT};
        image: none;
    }}

    QPushButton {{
        border: 1px solid {c.HAIRLINE};
        padding: 9px 18px;
        font-family: {c.FONT_FAMILY_MONO};
        font-size: 14px;
        background-color: transparent;
        color: {c.TEXT};
    }}
    QPushButton:hover {{ border-color: {c.TEXT}; }}
    QPushButton:disabled {{ color: {c.TEXT_DIM}; border-color: {c.HAIRLINE}; }}

    QPushButton[class="primary"], QPushButton[class="success"] {{
        background-color: {c.TEXT};
        border-color: {c.TEXT};
        color: {c.GROUND};
        padding: 10px 22px;
    }}
    QPushButton[class="primary"]:hover, QPushButton[class="success"]:hover {{
        background-color: {c.LIFT};
        border-color: {c.LIFT};
    }}
    QPushButton[class="primary"]:pressed, QPushButton[class="success"]:pressed {{
        background-color: {c.TEXT_SOFT};
        border-color: {c.TEXT_SOFT};
    }}
    QPushButton[class="primary"]:disabled {{
        background-color: {c.RAISED};
        border-color: {c.RAISED};
        color: {c.TEXT_DIM};
    }}

    QPushButton[class="danger"] {{
        background-color: transparent;
        color: {c.ACCENT};
        border: 1px solid {c.ACCENT};
    }}
    QPushButton[class="danger"]:hover {{ background-color: {c.ACCENT}; color: {c.ON_ACCENT}; }}

    QPushButton[class="ghost"] {{
        background-color: transparent;
        border-color: transparent;
        color: {c.TEXT_SOFT};
        padding: 6px 12px;
    }}
    QPushButton[class="ghost"]:hover {{
        background-color: {c.HOVER};
        color: {c.TEXT};
    }}

    QPushButton[class="link"] {{
        background-color: transparent;
        border: none;
        color: {c.TEXT};
        font-family: {c.FONT_FAMILY};
        text-decoration: underline;
        padding: 2px;
    }}
    QPushButton[class="link"]:hover {{ color: {c.LIFT}; }}

    QPushButton[class="icon"] {{
        background-color: transparent;
        border-color: transparent;
        padding: 4px;
        color: {c.TEXT_SOFT};
    }}
    QPushButton[class="icon"]:hover {{
        border-color: {c.HAIRLINE};
        color: {c.TEXT};
    }}

    QPushButton[class="navitem"] {{
        background-color: transparent;
        border: none;
        color: {c.TEXT_SOFT};
        text-align: left;
        padding: 10px 12px;
        font-family: {c.FONT_FAMILY};
        font-size: 15px;
    }}
    QPushButton[class="navitem"]:hover {{
        background-color: {c.HOVER};
        color: {c.TEXT};
    }}
    QPushButton[class="navitem-active"] {{
        background-color: {c.RAISED};
        border: none;
        color: {c.TEXT};
        text-align: left;
        padding: 10px 12px;
        font-family: {c.FONT_FAMILY};
        font-size: 15px;
    }}

    QPushButton[class="profile-item"] {{
        background-color: transparent;
        border: none;
        color: {c.TEXT_SOFT};
        text-align: left;
        padding: 8px;
        font-family: {c.FONT_FAMILY};
    }}
    QPushButton[class="profile-item"]:hover {{
        background-color: {c.HOVER};
        color: {c.TEXT};
    }}
    QPushButton[class="profile-item-active"] {{
        background-color: {c.RAISED};
        border: none;
        color: {c.TEXT};
        text-align: left;
        padding: 8px;
        font-family: {c.FONT_FAMILY};
    }}

    QListWidget {{
        background-color: {c.GROUND};
        color: {c.TEXT};
        border: 1px solid {c.HAIRLINE};
        padding: 0;
        outline: none;
    }}
    QListWidget::item {{
        background-color: transparent;
        border-bottom: 1px solid {c.HAIRLINE};
        padding: 2px;
        margin: 0;
    }}
    QListWidget::item:selected, QListWidget::item:hover {{
        background-color: {c.HOVER};
    }}

    QMenu {{
        background-color: {c.RAISED};
        border: 1px solid {c.HAIRLINE};
        padding: 4px;
    }}
    QMenu::item {{
        padding: 8px 14px;
        color: {c.TEXT_SOFT};
        font-size: 14px;
    }}
    QMenu::item:selected {{
        background-color: {c.HOVER};
        color: {c.TEXT};
    }}
    QMenu::separator {{
        height: 1px;
        background: {c.HAIRLINE};
        margin: 4px 0;
    }}

    QMessageBox {{
        background-color: {c.RAISED};
    }}

    QTabWidget::pane {{
        border: none;
    }}

    QStatusBar {{
        background-color: {c.PANE};
        color: {c.TEXT_SOFT};
    }}
    """
