"""Explicitly create or reset an administrator. Never runs at API startup."""
import argparse,getpass,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from email_validator import validate_email,EmailNotValidError
from sqlalchemy import select
from app.database import SessionLocal
from app.models import AdminUser
from app.security import hash_password
parser=argparse.ArgumentParser(description="Create or explicitly reset a portfolio administrator")
parser.add_argument("--email",help="Admin email; prompts when omitted")
parser.add_argument("--reset-password",action="store_true",help="Allow resetting an existing administrator")
args=parser.parse_args()
raw_email=(args.email or input("Admin email: ")).strip().lower()
try:email=validate_email(raw_email,check_deliverability=False).normalized.lower()
except EmailNotValidError as exc:raise SystemExit(f"Invalid email: {exc}")
password=getpass.getpass("New password: ");confirmation=getpass.getpass("Confirm password: ")
if password!=confirmation:raise SystemExit("Passwords do not match")
if len(password)<12:raise SystemExit("Password must contain at least 12 characters")
with SessionLocal() as db:
 user=db.scalar(select(AdminUser).where(AdminUser.email==email))
 if user and not args.reset_password:raise SystemExit("Admin already exists. Re-run with --reset-password to change its password.")
 if user:user.password_hash=hash_password(password);user.is_active=True;action="reset"
 else:db.add(AdminUser(email=email,password_hash=hash_password(password),is_active=True));action="created"
 db.commit()
print(f"Administrator {action}: {email}. Plaintext password was not logged.")
