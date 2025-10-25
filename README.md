# 👥 HR & Talent Sourcing Toolkit

![Python](https://img.shields.io/badge/Python-3.12-blue) ![Framework](https://img.shields.io/badge/GUI-PySimpleGUI-orange)

![Database](https://img.shields.io/badge/Database-SQLite3-lightgrey) ![License](https://img.shields.io/badge/License-MIT-green)

---

## 📘 Overview

The **HR & Talent Sourcing Toolkit** is a desktop application built to help recruiters and HR professionals manage candidates efficiently.

It allows adding, searching, filtering, and exporting candidate data, along with a built-in **match scoring system** that compares candidate skills against a job description.

This project showcases expertise in **Python automation, database design, UI development, and HR process optimization** .

---

## 🚀 Features

✅ Add and manage candidate profiles (Name, Email, Job Title, Skills, Experience, Location)

✅ Search or filter by keywords or location

✅ Delete records directly from the interface

✅ Export shortlists to Excel with one click

✅ Match candidates to job descriptions using keyword scoring

✅ Local SQLite3 database — no cloud required

✅ Simple and modern PySimpleGUI interface

✅ Logging system for full traceability

---

## 🧱 Folder Structure

```
HR_Talent_Toolkit/
│
├── data/                 # Local database (candidates.db)
├── exports/              # Generated Excel shortlists
│   └── shortlists/
├── logs/                 # App activity logs
│   └── app.log
├── modules/              # App modules
│   ├── db_manager.py
│   ├── ui_layout.py
│   ├── export_manager.py
│   └── match_engine.py
│
├── main.py               # App entry point
├── requirements.txt
├── .gitignore
├── LICENSE.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/HR_Talent_Toolkit.git
cd HR_Talent_Toolkit
```

### 2️⃣ Create a Virtual Environment

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate   # (Windows)
# source .venv/bin/activate  (Mac/Linux)
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
python main.py
```

---

## 🧩 Example Candidate Records

| Name         | Email                                         | Job Title          | Skills                     | Experience (yrs) | Location |
| ------------ | --------------------------------------------- | ------------------ | -------------------------- | ---------------- | -------- |
| Ahmed Ali    | [ahmed@example.com](mailto:ahmed@example.com) | Data Analyst       | Python, SQL, Excel         | 3                | Amman    |
| Lina Youssef | [lina@example.com](mailto:lina@example.com)   | HR Specialist      | Recruitment, ATS, Sourcing | 5                | Remote   |
| Omar Nasser  | [omar@example.com](mailto:omar@example.com)   | Frontend Developer | React, JavaScript, HTML    | 4                | Jordan   |

**Example Job Description (for Matching):**

> "Looking for a Data Analyst skilled in Python, SQL, and Power BI with 2+ years of experience."

The app will automatically score and display candidate match percentages (e.g., _Ahmed Ali — 85% match_ ).

---

## 📤 Export Example

A shortlist exported to Excel might look like:

| Name         | Job Title     | Skills                     | Experience | Location | Match (%) |
| ------------ | ------------- | -------------------------- | ---------- | -------- | --------- |
| Ahmed Ali    | Data Analyst  | Python, SQL, Excel         | 3          | Amman    | 85%       |
| Lina Youssef | HR Specialist | Recruitment, ATS, Sourcing | 5          | Remote   | —         |

---

## 🧰 Tech Stack

| Component            | Technology            |
| -------------------- | --------------------- |
| Programming Language | Python 3.12           |
| GUI                  | PySimpleGUI           |
| Database             | SQLite3               |
| Data Export          | pandas, openpyxl      |
| Optional NLP         | spaCy                 |
| Logging              | Python logging module |

---

## 🧠 Future Enhancements

- 🔹 Integrate AI Resume Analyzer module (for auto skill extraction)
- 🔹 Add candidate resume upload and parsing
- 🔹 Visual analytics (charts for skill distribution, hiring funnel)
- 🔹 Cloud sync option (Firebase or Supabase)
- 🔹 Export to PDF with branded templates

---

## 👤 Author

**Mohammed Yamin**

📍 Amman, Jordan

💼 Talent Acquisition Specialist & Python Developer

📧 [moyamingo1234@gmail.com](mailto:moyamingo1234@gmail.com)

---

## 📜 License

This project is licensed under the **MIT License** — see [LICENSE.txt](https://chatgpt.com/c/LICENSE.txt) for details.
