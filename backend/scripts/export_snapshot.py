import argparse,json,sys,urllib.request
from pathlib import Path
target=Path(__file__).resolve().parents[2]/"frontend"/"src"/"content"/"exported-snapshot.json"
parser=argparse.ArgumentParser(description="Export the latest published portfolio snapshot")
parser.add_argument("--api-url",help="Optional running API content URL, e.g. http://localhost:5173/api/v1/public/content")
args=parser.parse_args()
if args.api_url:
    with urllib.request.urlopen(args.api_url,timeout=20) as response:data=json.load(response)
else:
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    from fastapi.encoders import jsonable_encoder
    from app.database import SessionLocal
    from app.routers.public import content
    with SessionLocal() as db:data=jsonable_encoder(content(db))
target.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
print(f"Exported {target}")
