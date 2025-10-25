import logging
import os
import PySimpleGUI as sg
from modules import db_manager, ui_layout

# --- logging setup ---
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s'
)
logger = logging.getLogger("hr_toolkit")

def main():
    # make sure folders exist
    os.makedirs("logs", exist_ok=True)
    os.makedirs("exports/shortlists", exist_ok=True)

    # init database
    db_manager.init_db()

    # build GUI
    window = ui_layout.build_window()

    # event loop
    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Exit"):
            break

        ui_layout.handle_event(window, event, values, logger)

    window.close()

if __name__ == "__main__":
    main()
