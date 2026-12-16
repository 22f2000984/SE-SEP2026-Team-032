"""Builds Milestone5_Final_Report_Team032.pdf: the new summary pages, followed by the reports of the earlier milestones.
Run it from the project folder:  python3 "Milestone 5/build_final_report.py"
Needs Google Chrome (CHROME below), pdfinfo and pdfunite. jira_issues.json and github.json are saved copies of the trackers."""
import html
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

APPENDICES = [
    ("Appendix A. Milestone 1 report: user requirements", "Milestone 1/Team032_Software_Engineering_Milestone_1_Report.pdf"),
    ("Appendix B. Milestone 2 report: schedule, design and frontend", "Milestone 2/Milestone2_Report_Team032.pdf"),
    ("Appendix C. Milestone 3 report: Sprint 1", "Milestone 3/Milestone3_Report_Team032.pdf"),
    ("Appendix D. Milestone 4 report: Sprint 2, testing and fixes", "Milestone 4/Milestone4_Report_Team032.pdf"),
    ("Appendix E. Architecture overview", "Milestone 4/Architecture_Overview_Team032.pdf"),
]


def table(headings, rows):
    out = "<table><tr>"
    for heading in headings:
        out += "<th>" + html.escape(heading) + "</th>"
    out += "</tr>"
    for row in rows:
        out += "<tr>"
        for cell in row:
            out += "<td>" + html.escape(str(cell)) + "</td>"
        out += "</tr>"
    return out + "</table>"


def page_count(path):
    text = subprocess.run(["pdfinfo", path], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", text).group(1))


def load(name):
    with open(os.path.join(HERE, name)) as file:
        return json.load(file)


def build_body():
    jira = load("jira_issues.json")
    github = load("github.json")
    body = ""

    body += "<h2>1. Project overview</h2>"
    body += ("<p>IITM BS students need career guidance, but cannot easily find a suitable mentor. The client (the IIC team) asked for a "
             "platform where the client, not the student, does the matching, and where nobody can browse other people's profiles. "
             "Mentor Connect does this: students describe what they need, mentors what they offer, the admin proposes and confirms "
             "matches, and weekly check-ins show which mentorships need help.</p>")

    body += "<h2>2. User identification and user stories</h2>"
    body += table(["User type", "Who", "What they do"], [
        ["Primary: student", "Current IITM BS students", "Describe their needs, respond to a proposed mentor, check in, give feedback"],
        ["Primary: mentor", "Graduates, alumni and professionals", "Describe their expertise and availability, accept or decline, check in"],
        ["Secondary: admin", "Programme administrators (IIC team, the client)", "Verify mentors, match, follow up, review the programme"],
        ["Tertiary", "Faculty, teaching assistants, employers, families, service providers", "Affected by the platform; not direct users"],
    ])
    body += "<p>Milestone 1 defined 21 SMART user stories from a survey and the client meeting (full text in Appendix A).</p>"
    body += table(["Stories", "What they cover", "Where in the app"], [
        ["US-S01, US-S02", "Register, keep the student profile and needs up to date", "Register, Student profile"],
        ["US-S03 to US-S06", "Goals, subject or career area, format, duration, availability", "Student profile"],
        ["US-S07, US-S08, US-S11", "See the assigned mentor, respond, see status and next step", "My Mentor, Dashboard"],
        ["US-S09, US-S10", "Raise a concern, give feedback", "My Mentor, Check-ins"],
        ["US-M01 to US-M03", "Register, keep expertise and availability, respond", "Mentor profile and dashboard"],
        ["US-C01, US-C05, US-C06", "See profiles, maintain mentor information, protect them by role", "Admin Students and Mentors"],
        ["US-C02 to US-C04", "Match, record and notify, manage the status", "Admin Matches (with Smart Match)"],
        ["US-C07", "Overview and follow-up needs", "Admin Overview and Pulse"],
    ])

    body += "<h2>3. Tools and technologies</h2>"
    body += table(["Area", "Tool", "Used for"], [
        ["Frontend", "Vue 3, Vue Router, Vite", "The website"],
        ["Frontend tests", "Vitest", "63 tests"],
        ["Backend", "Python, Flask, Flask-CORS, gunicorn", "The API and the live server"],
        ["Database", "SQLite (local), Supabase Postgres (live), SQLAlchemy, psycopg2", "Storing the data"],
        ["Security", "PyJWT, hashed passwords, role checks", "Login and access control"],
        ["AI", "OpenAI gpt-4o-mini, pydantic", "Smart Match and Pulse review; every AI answer is checked, with a rule fallback"],
        ["Email", "Brevo", "Proposal, confirmation and reminder emails"],
        ["API description", "OpenAPI (swagger.yaml), Swagger UI", "Documentation at /api/docs"],
        ["Backend tests", "pytest, openapi-spec-validator", "160 tests"],
        ["Hosting", "Render (API), Vercel (website), GitHub Actions", "Deployment and scheduled jobs"],
        ["Version control", "Git, GitHub (branches and pull requests)", "Code and reviews"],
        ["Planning", "Jira (project KAN): timeline and board", "Sprints and tasks"],
        ["Research and meetings", "Google Forms, Google Meet", "Survey and scrum meetings"],
        ["AI assistance", "Claude Code", "Help with code, tests and documents"],
    ])

    body += "<h2>4. Issue tracking</h2>"
    body += ("<p>Work was planned in Jira: an epic for each milestone or sprint, one owner per task, and the columns To Do, In Progress, "
             "In Review and Done. The Jira Timeline served as the Gantt chart and the board as the Kanban board (pictures in Appendix B). "
             "Code problems and code work were tracked as GitHub issues and pull requests.</p>")
    body += "<h3>4.1 Jira tasks (copied from Jira on 16 December 2026)</h3>"
    rows = []
    for issue in jira:
        rows.append([issue["key"], issue["summary"], issue["owner"], issue["status"]])
    body += table(["Key", "Task", "Owner", "Status"], rows)
    body += "<h3>4.2 GitHub issues</h3>"
    rows = []
    for issue in sorted(github["issues"], key=lambda item: item["number"]):
        rows.append(["#" + str(issue["number"]), issue["title"], issue["state"].title()])
    body += table(["No.", "Issue", "State"], rows)
    body += "<h3>4.3 GitHub pull requests</h3>"
    rows = []
    for pull in sorted(github["pulls"], key=lambda item: item["number"]):
        rows.append(["#" + str(pull["number"]), pull["title"], pull["state"].title()])
    body += table(["No.", "Pull request", "State"], rows)

    body += "<h2>5. Milestones 1 to 6</h2>"
    body += table(["Milestone", "Dates (2026)", "What was delivered", "Details"], [
        ["1. Requirements", "until 25 Oct", "Users, survey, 21 SMART user stories", "Appendix A"],
        ["2. Planning and design", "26 Oct to 1 Nov", "Sprint plan, components, class and database design, frontend pages", "Appendix B"],
        ["3. Sprint 1", "2 to 22 Nov", "Core APIs, Swagger, pytest, first user feedback", "Appendix C"],
        ["4. Sprint 2", "23 Nov to 6 Dec", "Remaining APIs, Smart Match, Pulse, emails, tests, deployment", "Appendix D"],
        ["5. Final submission", "7 to 20 Dec", "Fixes, checked AI answers, README, code ZIP, this report, presentation and video", "Sections 6 and 7"],
        ["6. Final presentation", "after submission", "Presentation of the project to the evaluators", "Presentation slides and video"],
    ])

    body += "<h2>6. The final working prototype</h2>"
    body += table(["Item", "Where"], [
        ["Website", "https://se-sep2026-team-032-frontend.vercel.app"],
        ["API", "https://mentor-connect-api-owhe.onrender.com"],
        ["API documentation", "https://mentor-connect-api-owhe.onrender.com/api/docs"],
        ["Run instructions", "README.md in the code ZIP"],
    ])
    body += ("<p><b>Changes after the Milestone 4 report.</b> Every answer from the AI is now checked with pydantic "
             "(services/ai_schemas.py) before the app uses it: the fields and types must match, a fit score is kept between 0 and 100, "
             "and a check-in verdict must be one of the three known ones. An answer with the wrong shape is ignored and the app's "
             "own rules are used. Seven tests were added.</p>")

    body += "<h2>7. Testing and known limits</h2>"
    body += table(["Check", "Result"], [
        ["Backend tests (pytest)", "160 passed"],
        ["Frontend tests (Vitest)", "63 passed"],
        ["Bugs found and fixed, with responses before and after", "Appendix D, sections 6, 6.1 and 6.2"],
    ])
    body += ("<ul><li>The live OpenAI and Brevo calls have not been checked end to end. Without them the app uses its rules and logs the emails.</li>"
             "<li>The results of a second user feedback session are not recorded in this report.</li>"
             "<li>The free server sleeps when unused, so the first request can be slow.</li>"
             "<li>Not built: Google sign-in, a database migration tool, pagination of long admin lists.</li>"
             "<li>The appendices are the reports as written at their milestone. Their counts and plans describe that date; "
             "this front part describes the final state.</li></ul>")
    return body


STYLE = """<style>
@page { size: A4; margin: 16mm 15mm }
body { font-family: Helvetica, Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1f2937 }
h1 { font-size: 28pt; color: #3b1f6b; margin: 0 0 10px }
h2 { font-size: 15pt; color: #3b1f6b; border-bottom: 2px solid #6b3fa0; padding-bottom: 3px; margin-top: 18px; break-after: avoid }
h3 { font-size: 11.5pt; color: #5b2a86; break-after: avoid }
table { border-collapse: collapse; width: 100%; font-size: 8.8pt; margin: 8px 0 }
th, td { border: 1px solid #cfd6e4; padding: 4px 6px; text-align: left; vertical-align: top }
th { background: #efe9f8 }
tr { break-inside: avoid }
.cover { text-align: center; padding-top: 55mm; break-after: page }
.toc { break-after: page }
.line { display: flex; margin: 7px 0 } .line i { flex: 1; border-bottom: 1px dotted #999; margin: 0 6px 4px }
</style>"""

COVER = """<div class="cover"><h1>Final Project Report</h1><h2 style="border:0">Student Mentoring and Career Support Platform<br>Mentor Connect</h2>
<p><b>Team 032: Himalayan Coders</b><br>IIT Madras BS, Software Engineering, September 2026</p>
<p>Ankur Maurya (21f2000153)<br>Adnan Mustafa (22f1001877)<br>Himanshu Rathor (24f2003563)<br>Hemendra Kumar Sharma (22f2000984)<br>
Bojannagari Pavan Kumar Reddy (23f1002464)</p><p>Milestones 1 to 6</p></div>"""

SECTIONS = ["1. Project overview", "2. User identification and user stories", "3. Tools and technologies", "4. Issue tracking",
            "5. Milestones 1 to 6", "6. The final working prototype", "7. Testing and known limits"]


def print_pdf(page, path):
    source = os.path.join(HERE, "final_report_front.html")
    with open(source, "w") as file:
        file.write(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + path, "file://" + source],
                   check=True, capture_output=True, timeout=180)


def contents(numbers):
    out = '<div class="toc"><h2>Table of contents</h2>'
    for title in SECTIONS:
        out += f'<div class="line"><span>{title}</span><i></i><b>{numbers.get(title, 0)}</b></div>'
    for title, _ in APPENDICES:
        out += f'<div class="line"><span>{title}</span><i></i><b>{numbers.get(title, 0)}</b></div>'
    return out + "</div>"


def main():
    front = os.path.join(HERE, "front.pdf")
    body = build_body()
    numbers = {}
    for attempt in range(2):  # the first time finds the page numbers, the second time writes them in
        print_pdf("<!doctype html><meta charset='utf-8'>" + STYLE + COVER + contents(numbers) + body, front)
        for number in range(3, page_count(front) + 1):
            text = subprocess.run(["pdftotext", "-f", str(number), "-l", str(number), "-layout", front, "-"],
                                  capture_output=True, text=True, check=True).stdout
            for title in SECTIONS:
                if re.search(r"^\s*" + re.escape(title) + r"\s*$", text, re.M):
                    numbers[title] = number
        next_page = page_count(front) + 1
        for title, path in APPENDICES:
            numbers[title] = next_page
            next_page += page_count(os.path.join(ROOT, path))

    output = os.path.join(HERE, "Milestone5_Final_Report_Team032.pdf")
    parts = [front]
    for _, path in APPENDICES:
        parts.append(os.path.join(ROOT, path))
    subprocess.run(["pdfunite"] + parts + [output], check=True)
    os.remove(front)
    os.remove(os.path.join(HERE, "final_report_front.html"))
    print(page_count(output), "pages; missing headings:", [t for t in SECTIONS if t not in numbers])


main()
