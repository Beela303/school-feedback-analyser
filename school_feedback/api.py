"""FastAPI interface for importing and analysing school feedback."""
from io import BytesIO

import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse

from .analysis import analyse_feedback, load_feedback
from .report import create_visual_report

app = FastAPI(
    title="School Feedback Analyser API",
    description="Import survey comments and inspect explainable keyword themes.",
    version="1.0.0",
)
_feedback = load_feedback(pd.DataFrame({"comment": []}))


@app.get("/health")
def health():
    return {"status": "ok", "service": "school-feedback-insights"}


@app.post("/feedback/upload")
async def upload_feedback(file: UploadFile = File(...)):
    global _feedback
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a .csv file.")
    try:
        content = await file.read()
        incoming = pd.read_csv(BytesIO(content))
        _feedback = load_feedback(incoming)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not read feedback CSV: {exc}") from exc
    return {"message": "Feedback imported.", "rows": len(_feedback)}


@app.get("/analysis/summary")
def summary():
    return analyse_feedback(_feedback)


@app.get("/reports/visual")
def visual_report():
    if _feedback.empty:
        raise HTTPException(status_code=400, detail="Upload feedback before requesting a report.")
    path = create_visual_report(_feedback)
    return StreamingResponse(open(path, "rb"), media_type="image/png",
                             headers={"Content-Disposition": 'inline; filename="feedback_report.png"'})
