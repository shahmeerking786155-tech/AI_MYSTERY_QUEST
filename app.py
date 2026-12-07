import os
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from dotenv import load_dotenv
from database import init_db, save_result, get_history
from ai_helper import get_hint, ask_detective

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-development-secret")
init_db()

CASES = {
    "museum": {
        "title": "The Missing Moonstone",
        "category": "Museum Mystery",
        "difficulty": "Easy",
        "story": "The Moonstone vanished from its display shortly before the museum's evening exhibition. The room was locked for a short maintenance break. Study the statements and clues to work out what happened.",
        "suspects": [
            {"name": "Mira — Curator", "detail": "Had access to the display cabinet and was preparing the exhibition."},
            {"name": "Omar — Guide", "detail": "Was leading a tour near the gallery and noticed a flickering light."},
            {"name": "Lena — Technician", "detail": "Was asked to check the gallery lights during the maintenance break."}
        ],
        "evidence": [
            {"title": "Maintenance Log", "detail": "The light check was scheduled for 6:10 PM, not 5:45 PM."},
            {"title": "Dust-Free Gloves", "detail": "A clean pair of display gloves was found beside the lighting control panel."},
            {"title": "Visitor Note", "detail": "A visitor remembers the display lights going out briefly at 5:45 PM."}
        ],
        "puzzle": "At what time did the lights briefly go out? Enter the time in the format 5:45 PM.",
        "puzzle_answer": "5:45 pm",
        "question": "Who had a reason to be near the lighting controls when the lights went out?",
        "solution": "Lena, the technician, is the strongest lead: the visitor's note places the outage at 5:45 PM, while the maintenance log says her check was scheduled for 6:10 PM. The timing mismatch needs explaining. The clues are intentionally suggestive rather than proof of wrongdoing."
    },
    "garden": {
        "title": "The Vanishing Blue Ribbon",
        "category": "Community Fair",
        "difficulty": "Easy",
        "story": "The blue ribbon for the community garden contest disappeared before the award photo. No one left the fairground. Compare the timeline and clues to find the most likely explanation.",
        "suspects": [
            {"name": "Ayaan — Judge", "detail": "Was arranging the award table and checking the winners list."},
            {"name": "Sara — Volunteer", "detail": "Was moving decorations between the stage and garden tent."},
            {"name": "Bilal — Gardener", "detail": "Was watering plants beside the award table."}
        ],
        "evidence": [
            {"title": "Ribbon Box", "detail": "The box was moved to the decoration tent at 3:20 PM."},
            {"title": "Photo Timestamp", "detail": "A fair photo shows the ribbon box still on the table at 3:10 PM."},
            {"title": "Volunteer Checklist", "detail": "Decorations were scheduled to be moved at 3:20 PM."}
        ],
        "puzzle": "What time was the ribbon box moved? Enter 3:20 PM.",
        "puzzle_answer": "3:20 pm",
        "question": "Which clue best establishes when the box was moved?",
        "solution": "The volunteer checklist and the photo timestamp establish the timeline: the box was still on the table at 3:10 PM and was moved with decorations at 3:20 PM. The most likely explanation is that it was moved accidentally with the decorations."
    }
}

@app.route("/")
def index():
    return render_template("index.html", cases=CASES)

@app.route("/case/<case_id>")
def case_detail(case_id):
    case = CASES.get(case_id)
    if not case:
        flash("That mystery case could not be found.", "error")
        return redirect(url_for("index"))
    session.setdefault("progress", {})
    progress = session["progress"].get(case_id, {"puzzle_solved": False, "evidence": [], "score": 0})
    return render_template("case.html", case=case, case_id=case_id, progress=progress)

@app.post("/case/<case_id>/puzzle")
def submit_puzzle(case_id):
    case = CASES.get(case_id)
    if not case:
        return jsonify(ok=False, message="Case not found."), 404
    answer = request.form.get("answer", "").strip().lower()
    session.setdefault("progress", {})
    progress = session["progress"].get(case_id, {"puzzle_solved": False, "evidence": [], "score": 0})
    if answer == case["puzzle_answer"]:
        if not progress["puzzle_solved"]:
            progress["score"] += 20
        progress["puzzle_solved"] = True
        session["progress"][case_id] = progress
        session.modified = True
        return jsonify(ok=True, message="Correct! You earned 20 points.", score=progress["score"])
    return jsonify(ok=False, message="Not quite. Review the evidence and try again.", score=progress["score"])

@app.post("/case/<case_id>/evidence")
def collect_evidence(case_id):
    case = CASES.get(case_id)
    if not case:
        return jsonify(ok=False, message="Case not found."), 404
    index = request.form.get("index", type=int)
    if index is None or index < 0 or index >= len(case["evidence"]):
        return jsonify(ok=False, message="Invalid evidence selection."), 400
    session.setdefault("progress", {})
    progress = session["progress"].get(case_id, {"puzzle_solved": False, "evidence": [], "score": 0})
    if index not in progress["evidence"]:
        progress["evidence"].append(index)
        progress["score"] += 5
    session["progress"][case_id] = progress
    session.modified = True
    return jsonify(ok=True, message="Evidence added to your case board.", score=progress["score"], collected=progress["evidence"])

@app.post("/case/<case_id>/hint")
def hint(case_id):
    case = CASES.get(case_id)
    if not case:
        return jsonify(ok=False, message="Case not found."), 404
    return jsonify(ok=True, hint=get_hint(case))

@app.post("/case/<case_id>/chat")
def chat(case_id):
    case = CASES.get(case_id)
    if not case:
        return jsonify(ok=False, message="Case not found."), 404
    question = request.form.get("question", "").strip()
    if not question:
        return jsonify(ok=False, message="Please type a question."), 400
    answer, demo = ask_detective(case, question)
    return jsonify(ok=True, answer=answer, demo=demo)

@app.post("/case/<case_id>/finish")
def finish(case_id):
    case = CASES.get(case_id)
    if not case:
        flash("Case not found.", "error")
        return redirect(url_for("index"))
    progress = session.get("progress", {}).get(case_id, {"score": 0, "puzzle_solved": False, "evidence": []})
    save_result(case["title"], progress.get("score", 0), "Puzzle solved" if progress.get("puzzle_solved") else "Investigation incomplete")
    return render_template("result.html", case=case, progress=progress)

@app.route("/history")
def history():
    return render_template("history.html", history=get_history())

if __name__ == "__main__":
    app.run(debug=True)
