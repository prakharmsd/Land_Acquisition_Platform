import os

import uvicorn
from sqlalchemy.orm import Session

from app import auth
from app.database import engine
from app.main import app
from app.models import Project
from app.schemas import ProjectBase


def run():
    auth.DEMO_USERS["admin"]["password"] = os.environ["LAND_SMOKE_PASSWORD"]
    values = {
        name: "Smoke" if field.annotation is str else 10
        for name, field in ProjectBase.model_fields.items()
        if field.is_required()
    }
    values.update(
        state="Smoke Test State",
        district="Smoke Test District",
        project_type="Road",
        risk_score=0.2,
        risk_category="Low",
    )
    with Session(engine) as session:
        session.merge(Project(project_id="KAVACH-SMOKE-001", **values))
        session.commit()
    uvicorn.run(app, host="127.0.0.1", port=18400, access_log=False)


if __name__ == "__main__":
    run()
