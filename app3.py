import re
from pathlib import Path

import pandas as pd
import pyodbc
import streamlit as st

st.set_page_config(
    page_title="Football League Database",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #101d35;
    --navy-light: #1b2d4d;
    --green: #087f5b;
    --green-light: #10a875;
    --gold: #d6ad60;
    --ink: #17243b;
    --muted: #718096;
    --surface: #fbfcfa;
    --line: #d5e0e5;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    font-size: 17px;
}

.stApp {
    background:
        radial-gradient(ellipse at 7% 0%, rgba(16, 168, 117, .13), transparent 34%),
        radial-gradient(ellipse at 96% 10%, rgba(214, 173, 96, .12), transparent 30%),
        linear-gradient(135deg, #e6edf0 0%, #edf1ec 48%, #e4ebef 100%);
    color: var(--ink);
}

.block-container {
    max-width: 1500px;
    padding-top: 2.2rem;
    padding-bottom: 3.5rem;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 34px 38px;
    border-radius: 22px;
    color: #ffffff;
    background: linear-gradient(115deg, #101d35 0%, #1b3650 55%, #087f5b 120%);
    box-shadow: 0 14px 35px rgba(16, 29, 53, .18);
    margin-bottom: 28px;
    border: 1px solid rgba(255,255,255,.12);
}
.hero:after {
    content: "⚽";
    position: absolute;
    right: 42px;
    top: -27px;
    font-size: 150px;
    opacity: .10;
    transform: rotate(-17deg);
}
.hero h1 {
    margin: 0;
    font-size: 2.35rem;
    font-weight: 800;
    letter-spacing: -.8px;
    color: #ffffff;
}
.hero p {
    margin: 10px 0 0 2px;
    color: rgba(255,255,255,.78);
    font-size: 1rem;
    letter-spacing: .2px;
}

h1, h2, h3 {
    color: var(--navy);
    letter-spacing: -.35px;
}
h2 { font-weight: 800; font-size: 1.75rem; }
h3 { font-weight: 700; font-size: 1.35rem; }
p, label, [data-testid="stMarkdownContainer"] {
    font-size: 1.02rem;
}
[data-testid="stCaptionContainer"] {
    font-size: .94rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d35 0%, #172b45 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] * {
    color: #edf4fb;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] .stCaption {
    color: #b8c7d9;
}
[data-testid="stSidebar"] input {
    background: #f7f9fc !important;
    color: #17243b !important;
    border-radius: 9px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #f7f9fc;
    border-radius: 9px;
}
[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #17243b !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,.15);
}

div[data-testid="stButton"] button {
    min-height: 52px;
    font-size: 1rem;
    border-radius: 11px;
    border: 1px solid #dce6ee;
    background: linear-gradient(180deg, #ffffff, #f7fafc);
    color: #17304b;
    font-weight: 650;
    transition: all .18s ease;
    box-shadow: 0 3px 9px rgba(16, 29, 53, .045);
}
div[data-testid="stButton"] button:hover {
    border-color: var(--green);
    background: #eaf7f1;
    color: #066747;
    box-shadow: 0 5px 14px rgba(8, 127, 91, .12);
    transform: translateY(-1px);
}
div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(110deg, #087f5b, #10a875);
    color: white;
    border: 0;
}
div[data-testid="stButton"] button[kind="primary"]:hover {
    background: linear-gradient(110deg, #066b4d, #0b9468);
    color: white;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(250,252,250,.97);
    border: 1px solid var(--line) !important;
    border-radius: 16px !important;
    padding: 13px 15px 10px;
    box-shadow: 0 7px 20px rgba(16, 29, 53, .045);
    transition: all .2s ease;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #b8d9cc !important;
    box-shadow: 0 10px 25px rgba(16, 29, 53, .075);
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #fbfcfa, #e9f3ee);
    padding: 15px 20px;
    border: 1px solid #dcebe4;
    border-radius: 15px;
    box-shadow: 0 6px 18px rgba(16, 29, 53, .045);
}
[data-testid="stMetricLabel"] {
    color: #65758b;
    font-weight: 600;
}
[data-testid="stMetricValue"] {
    color: #087f5b;
    font-weight: 800;
}

[data-testid="stExpander"] {
    border: 1px solid #e2eaf1;
    border-radius: 11px;
    background: #f8fafc;
}
[data-testid="stExpander"] summary {
    color: #28445d;
    font-weight: 600;
}
[data-testid="stCode"] {
    border-radius: 11px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #cbd9df;
    border-radius: 15px;
    overflow: hidden;
    background: #fbfdfc;
    box-shadow: 0 9px 25px rgba(16, 29, 53, .09);
    padding: 5px;
}
[data-testid="stDataFrame"] [role="gridcell"],
[data-testid="stDataFrame"] [role="columnheader"] {
    font-size: 16px !important;
}
[data-testid="stDataFrame"] [role="columnheader"] {
    font-weight: 800 !important;
}
[data-testid="stDataFrame"] canvas {
    font-size: 16px !important;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}
hr {
    border-color: #dfe7ef;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
}
.small-note {
    color: var(--muted);
    font-size: .92rem;
}
footer { visibility: hidden; }

@media (max-width: 700px) {
    .hero { padding: 25px 22px; }
    .hero h1 { font-size: 1.7rem; }
    .hero:after { right: 12px; font-size: 95px; }
}
</style>
""", unsafe_allow_html=True)

BASE_DIR = Path(__file__).resolve().parent
SQL_FILE = BASE_DIR / "03_Operations1.sql"


def load_queries(path):
    if not path.exists():
        return []
    sql = path.read_text(encoding="utf-8-sig")
    # Remove USE statements and SQL Server's GO batch separators.
    sql = re.sub(r"(?im)^\s*USE\s+[\[\]\w.]+\s*;?\s*$", "", sql)
    sql = re.sub(r"(?im)^\s*GO\s*;?\s*$", "", sql)
    # The supplied operations file separates independent operations with blank lines.
    chunks = re.split(r"\n\s*\n+", sql)
    queries = []
    transaction_parts = []
    inside_transaction = False

    for chunk in chunks:
        chunk = chunk.strip()
        if not chunk:
            continue

        if re.match(r"(?is)^BEGIN\s+TRANSACTION\b", chunk):
            inside_transaction = True

        if inside_transaction:
            transaction_parts.append(chunk)
            if re.search(r"(?is)\b(COMMIT|ROLLBACK)\s+TRANSACTION\b", chunk):
                queries.append("\\n".join(transaction_parts))
                transaction_parts = []
                inside_transaction = False
        else:
            queries.append(chunk)

    if transaction_parts:
        queries.append("\\n".join(transaction_parts))

    return queries


def make_connection(server, database, trusted, username, password, driver):
    if trusted:
        connection_string = (
            f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
            "Trusted_Connection=yes;TrustServerCertificate=yes;"
        )
    else:
        connection_string = (
            f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
            f"UID={username};PWD={password};TrustServerCertificate=yes;"
        )
    return pyodbc.connect(connection_string, timeout=8)


def run_sql(connection, sql):
    cursor = connection.cursor()
    cursor.execute(sql)
    result_sets = []
    while True:
        if cursor.description:
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()
            result_sets.append((columns, rows))
        if not cursor.nextset():
            break
    connection.commit()
    cursor.close()
    return result_sets


if "connection" not in st.session_state:
    st.session_state.connection = None
if "connection_label" not in st.session_state:
    st.session_state.connection_label = ""
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "last_error" not in st.session_state:
    st.session_state.last_error = None

st.markdown("""
<div class="hero">
    <h1>⚽ Football League Database</h1>
    <p>SQL Server dashboard · Browse tables · Run project operations · View results</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Database connection")
    st.caption("Connect this dashboard to your SQL Server database.")

    driver = st.selectbox(
        "ODBC Driver",
        ["ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server",
         "SQL Server"],
        index=0
    )
    server = st.text_input("Server", value="localhost")
    database = st.text_input("Database", value="football_league_final_db")
    trusted = st.checkbox("Windows Authentication", value=True)

    username = ""
    password = ""
    if not trusted:
        username = st.text_input("SQL username")
        password = st.text_input("SQL password", type="password")

    if st.button("Connect", use_container_width=True, type="primary"):
        try:
            if st.session_state.connection is not None:
                st.session_state.connection.close()
            st.session_state.connection = make_connection(
                server, database, trusted, username, password, driver
            )
            st.session_state.connection_label = f"{server} / {database}"
            st.success("Connected successfully.")
            st.session_state.last_error = None
        except Exception as exc:
            st.session_state.connection = None
            st.error(f"Connection failed: {exc}")

    if st.session_state.connection is not None:
        st.success(f"Connected: {st.session_state.connection_label}")
        if st.button("Disconnect", use_container_width=True):
            try:
                st.session_state.connection.close()
            finally:
                st.session_state.connection = None
                st.session_state.connection_label = ""
            st.rerun()
    else:
        st.warning("Not connected")

    st.divider()
    st.markdown("**Connection examples**")
    st.code("localhost\\SQLEXPRESS", language="text")
    st.caption("If SQL Server uses a named instance, enter its name in the Server field.")

queries = load_queries(SQL_FILE)

if not SQL_FILE.exists():
    st.error(
        "The file 03_Operations1.sql was not found. "
        "Put it in the same folder as app.py."
    )
    st.stop()

left, right = st.columns([2, 1])
with left:
    st.subheader("Project operations")
    st.markdown(
        '<p class="small-note">Choose an operation. Its SQL will be executed on the connected database.</p>',
        unsafe_allow_html=True
    )
with right:
    st.metric("Operations detected", len(queries))

if not queries:
    st.warning("No SQL operations were found in 03_Operations1.sql.")
    st.stop()

# Search and category selection
search_text = st.text_input("🔎 Search in operations", placeholder="Example: players, salary, matches...")
filtered = [
    (index, query) for index, query in enumerate(queries)
    if search_text.lower() in query.lower()
]

# Display operations in a responsive grid.
for start in range(0, len(filtered), 2):
    cols = st.columns(2)
    for offset, (original_index, query) in enumerate(filtered[start:start + 2]):
        with cols[offset]:
            first_line = " ".join(query.split())
            title = first_line[:78] + ("..." if len(first_line) > 78 else "")
            with st.container(border=True):
                st.markdown(f"**Operation {original_index + 1}**")
                st.caption(title if title else "SQL operation")
                with st.expander("View SQL"):
                    st.code(query, language="sql")
                if st.button(
                    f"▶ Run operation {original_index + 1}",
                    key=f"run_{original_index}",
                    use_container_width=True
                ):
                    if st.session_state.connection is None:
                        st.session_state.last_error = "Connect to SQL Server first."
                        st.session_state.last_result = None
                    else:
                        try:
                            st.session_state.last_result = run_sql(
                                st.session_state.connection, query
                            )
                            st.session_state.last_error = None
                            st.session_state.last_query_number = original_index + 1
                        except Exception as exc:
                            try:
                                st.session_state.connection.rollback()
                            except Exception:
                                pass
                            st.session_state.last_error = str(exc)
                            st.session_state.last_result = None

st.divider()
st.subheader("📊 Execution output")

if st.session_state.last_error:
    st.error(st.session_state.last_error)
elif st.session_state.last_result is not None:
    st.caption(f"Output for operation {st.session_state.get('last_query_number', '')}")
    result_sets = st.session_state.last_result
    if not result_sets:
        st.success("Command executed successfully. It did not return a result table.")
    else:
        for number, (columns, rows) in enumerate(result_sets, start=1):
            if len(result_sets) > 1:
                st.markdown(f"**Result set {number}**")
            dataframe = pd.DataFrame.from_records(rows, columns=columns)
            st.dataframe(
                dataframe,
                use_container_width=True,
                hide_index=True,
                height=min(max(220, 54 + len(dataframe) * 38), 620)
            )
            st.caption(f"{len(dataframe)} row(s) returned · {len(columns)} column(s).")
else:
    st.info("The output of the operation you run will appear here.")

st.divider()
st.markdown(
    '<p class="small-note">Football League Database · Academic SQL project interface</p>',
    unsafe_allow_html=True
)
