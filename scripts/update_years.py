"""Set the years of experience in README.md, counted from the first role (May 2021)."""
import datetime, re, pathlib

START = datetime.date(2021, 5, 1)
today = datetime.date.today()
months = (today.year - START.year) * 12 + today.month - START.month
years = months // 6 / 2
text = f"{years:g}"

p = pathlib.Path("README.md")
s = p.read_text()
p.write_text(re.sub(r"<!--years-->.*?<!--/years-->", f"<!--years-->{text}<!--/years-->", s))
