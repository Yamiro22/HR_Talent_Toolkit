import PySimpleGUI as sg
from modules import db_manager
from modules import export_manager
from modules.match_engine import score_candidate_against_job

def _table_data(rows):
    table_rows = []
    for r in rows:
        table_rows.append([
            r["id"],
            r["name"],
            r["email"],
            r["job_title"],
            r["experience_years"],
            r["location"],
            r["skills"],
        ])
    return table_rows

def build_window():
    sg.theme("LightBlue2")

    # --- Add Candidate section ---
    add_col = [
        [sg.Text("Name", size=(14,1)), sg.Input(key="-NAME-")],
        [sg.Text("Email", size=(14,1)), sg.Input(key="-EMAIL-")],
        [sg.Text("Job Title", size=(14,1)), sg.Input(key="-TITLE-")],
        [sg.Text("Skills (comma-separated)", size=(14,1)), sg.Input(key="-SKILLS-")],
        [sg.Text("Experience (yrs)", size=(14,1)), sg.Input(key="-EXP-")],
        [sg.Text("Location", size=(14,1)), sg.Input(key="-LOC-")],
        [sg.Button("Add Candidate", key="-ADD-")],
    ]

    # --- Filter/Search / Export section ---
    search_col = [
        [sg.Text("Keyword (skill / title)"), sg.Input(key="-KEYWORD-", size=(20,1))],
        [sg.Text("Location"), sg.Input(key="-FLOC-", size=(20,1))],
        [sg.Button("Search", key="-SEARCH-"), sg.Button("Show All", key="-ALL-")],
        [sg.Text("Delete ID"), sg.Input(key="-DELID-", size=(6,1)), sg.Button("Delete", key="-DEL-")],
        [sg.Button("Export Shortlist to Excel", key="-EXPORT-")],
    ]

    # --- Job Match test section ---
    match_col = [
        [sg.Text("Job Description / Requirements")],
        [sg.Multiline(key="-JOBDESC-", size=(40,5))],
        [sg.Button("Score Match For All", key="-MATCH-")],
    ]

    table_headings = [
        "ID", "Name", "Email", "Job Title", "Exp (yrs)", "Location", "Skills"
    ]

    candidates = db_manager.get_all_candidates()
    table_block = [
        [sg.Table(
            values=_table_data(candidates),
            headings=table_headings,
            key="-TABLE-",
            expand_x=True,
            expand_y=True,
            auto_size_columns=True,
            justification="left",
            num_rows=12,
            enable_events=False
        )],
        [sg.StatusBar("", size=(80,1), key="-STATUS-")]
    ]

    layout = [
        [sg.Frame("Add Candidate", add_col, expand_x=True),
         sg.Frame("Find / Export", search_col, expand_x=True)],
        [sg.Frame("Match to Job", match_col, expand_x=True)],
        [sg.Frame("Candidates", table_block, expand_x=True, expand_y=True)]
    ]

    window = sg.Window(
        "HR & Talent Toolkit",
        layout,
        finalize=True,
        resizable=True
    )
    return window

def handle_event(window, event, values, logger):
    if event == "-ADD-":
        try:
            name = values["-NAME-"].strip()
            email = values["-EMAIL-"].strip()
            title = values["-TITLE-"].strip()
            skills = values["-SKILLS-"].strip()
            exp = float(values["-EXP-"]) if values["-EXP-"] else 0.0
            loc = values["-LOC-"].strip()

            if not name:
                window["-STATUS-"].update("❌ Name is required")
                return

            db_manager.add_candidate(name, email, title, skills, exp, loc)
            logger.info(f"Added candidate {name}")

            _refresh_table(window)
            window["-STATUS-"].update("✅ Candidate added")
        except Exception as e:
            window["-STATUS-"].update(f"❌ Error adding: {e}")

    if event == "-SEARCH-":
        kw = values["-KEYWORD-"].strip()
        loc = values["-FLOC-"].strip()
        results = db_manager.search_candidates(keyword=kw, location_filter=loc)
        window["-TABLE-"].update(values=_table_data(results))
        window["-STATUS-"].update(f"🔍 {len(results)} result(s)")

    if event == "-ALL-":
        _refresh_table(window)
        window["-STATUS-"].update("📋 Showing all candidates")

    if event == "-DEL-":
        try:
            cid = int(values["-DELID-"])
            db_manager.delete_candidate(cid)
            logger.info(f"Deleted candidate ID {cid}")
            _refresh_table(window)
            window["-STATUS-"].update("🗑️ Candidate deleted")
        except Exception as e:
            window["-STATUS-"].update(f"❌ Delete error: {e}")

    if event == "-EXPORT-":
        try:
            # export whatever is currently visible in table -> we'll just re-run the search filter
            kw = values["-KEYWORD-"].strip()
            loc = values["-FLOC-"].strip()
            current_list = db_manager.search_candidates(keyword=kw, location_filter=loc)
            from_path = export_manager.export_shortlist_to_excel(current_list)
            logger.info(f"Exported shortlist to {from_path}")
            window["-STATUS-"].update(f"📤 Exported: {from_path}")
        except Exception as e:
            window["-STATUS-"].update(f"❌ Export error: {e}")

    if event == "-MATCH-":
        job_text = values["-JOBDESC-"].strip()
        if not job_text:
            window["-STATUS-"].update("⚠️ Add job description first")
            return

        scored_rows = []
        for c in db_manager.get_all_candidates():
            m = score_candidate_against_job(c["skills"] or "", job_text)
            scored_rows.append([
                c["id"],
                f"{c['name']} ({m}%)",
                c["email"],
                c["job_title"],
                c["experience_years"],
                c["location"],
                c["skills"],
            ])

        window["-TABLE-"].update(values=scored_rows)
        window["-STATUS-"].update("📊 Scored all candidates vs job description")

def _refresh_table(window):
    candidates = db_manager.get_all_candidates()
    window["-TABLE-"].update(values=_table_data(candidates))
