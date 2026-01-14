# ===================== IMPORTS =====================
from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import RedirectResponse, HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from passlib.context import CryptContext
from datetime import datetime
import sqlite3
import os
from estimate_engine.brickwork import brickwork_estimate
from estimate_engine.rcc_column import rcc_column_estimate
from estimate_engine.rcc_slab import rcc_slab_estimate



# ===================== APP SETUP =====================
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# make templates globally available
app.state.templates = templates

# static files
app.mount("/static", StaticFiles(directory="static"), name="static")


# ===================== CSS =====================
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


app.mount("/static", StaticFiles(directory="static"), name="static")

# ===================== ROOT =====================
@app.get("/")
def root():
    return RedirectResponse("/dashboard")

# ===================== PASSWORD =====================
pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

# ===================== DATABASE =====================
def get_db():
    return sqlite3.connect("database.db", check_same_thread=False)

def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS library (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            category TEXT,
            filename TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS notices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS materials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            unit TEXT,
            current_price REAL,
            updated_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS material_price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            material_id INTEGER,
            price REAL,
            updated_at TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ===================== AUTH =====================
def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

# ===================== LOGIN =====================
@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(request: Request, email: str = Form(...), password: str = Form(...)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE email=?", (email,))
    row = cur.fetchone()
    conn.close()

    if row and verify_password(password, row[0]):
        response = RedirectResponse("/dashboard", status_code=302)
        response.set_cookie("user", email)
        return response

    return templates.TemplateResponse(
        "login.html",
        {"request": request, "error": "Invalid login"}
    )

# ===================== DASHBOARD =====================
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    user = request.cookies.get("user")
    if not user:
        return RedirectResponse("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT name, unit, current_price, updated_at FROM materials")
    materials = cur.fetchall()

    cur.execute("""
        SELECT title, content, created_at
        FROM news
        ORDER BY id DESC
        LIMIT 5
    """)
    news_list = cur.fetchall()

    cur.execute("""
        SELECT message, created_at
        FROM notices
        ORDER BY id DESC
        LIMIT 5
    """)
    notices = cur.fetchall()

    conn.close()

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "user": user,
            "materials": materials,
            "news_list": news_list,
            "notices": notices
        }
    )

# ===================== MATERIALS =====================
@app.get("/materials/manage", response_class=HTMLResponse)
def manage_materials(request: Request):
    if request.cookies.get("user") != "admin@projuktibid.com":
        return RedirectResponse("/dashboard")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, unit, current_price FROM materials")
    materials = cur.fetchall()
    conn.close()

    return templates.TemplateResponse(
        "materials_manage.html",
        {"request": request, "materials": materials}
    )

@app.post("/materials/manage")
def update_material(material_id: int = Form(...), price: float = Form(...)):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "UPDATE materials SET current_price=?, updated_at=? WHERE id=?",
        (price, now, material_id)
    )

    cur.execute(
        "INSERT INTO material_price_history (material_id, price, updated_at) VALUES (?, ?, ?)",
        (material_id, price, now)
    )

    conn.commit()
    conn.close()

    return RedirectResponse("/materials/manage", status_code=302)

# ===================== LIBRARY =====================
@app.get("/library", response_class=HTMLResponse)
def library(request: Request):
    if not request.cookies.get("user"):
        return RedirectResponse("/login")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, category, filename FROM library")
    books = cur.fetchall()
    conn.close()

    return templates.TemplateResponse(
        "library.html",
        {"request": request, "books": books}
    )

@app.get("/library/read/{book_id}")
def read_pdf(book_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT filename FROM library WHERE id=?", (book_id,))
    row = cur.fetchone()
    conn.close()

    if row:
        return FileResponse(f"pdfs/{row[0]}", media_type="application/pdf")

@app.get("/library/download/{book_id}")
def download_pdf(book_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT filename FROM library WHERE id=?", (book_id,))
    row = cur.fetchone()
    conn.close()

    if row:
        return FileResponse(
            f"pdfs/{row[0]}",
            filename=row[0],
            media_type="application/pdf"
        )

# ===================== UPLOAD =====================
@app.get("/library/upload", response_class=HTMLResponse)
def upload_form(request: Request):
    if request.cookies.get("user") != "admin@projuktibid.com":
        return RedirectResponse("/dashboard")

    return templates.TemplateResponse("library_upload.html", {"request": request})

@app.post("/library/upload")
def upload_pdf(
    title: str = Form(...),
    category: str = Form(...),
    file: UploadFile = File(...)
):
    os.makedirs("pdfs", exist_ok=True)
    file_path = f"pdfs/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO library (title, category, filename) VALUES (?, ?, ?)",
        (title, category, file.filename)
    )
    conn.commit()
    conn.close()

    return RedirectResponse("/library", status_code=302)

# ===================== NEWS =====================
@app.get("/news/manage", response_class=HTMLResponse)
def manage_news(request: Request):
    if request.cookies.get("user") != "admin@projuktibid.com":
        return RedirectResponse("/dashboard")

    return templates.TemplateResponse("news_manage.html", {"request": request})

@app.post("/news/manage")
def add_news(title: str = Form(...), content: str = Form(...)):
    now = datetime.now().strftime("%Y-%m-%d")

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO news (title, content, created_at) VALUES (?, ?, ?)",
        (title, content, now)
    )
    conn.commit()
    conn.close()

    return RedirectResponse("/dashboard", status_code=302)

# ===================== NOTICE =====================
@app.get("/notice/manage", response_class=HTMLResponse)
def manage_notice(request: Request):
    if request.cookies.get("user") != "admin@projuktibid.com":
        return RedirectResponse("/dashboard")

    return templates.TemplateResponse("notice_manage.html", {"request": request})

@app.post("/notice/manage")
def add_notice(message: str = Form(...)):
    now = datetime.now().strftime("%Y-%m-%d")

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO notices (message, created_at) VALUES (?, ?)",
        (message, now)
    )
    conn.commit()
    conn.close()

    return RedirectResponse("/dashboard", status_code=302)

# ===================== MATERIALS ADD =====================
@app.get("/materials/add", response_class=HTMLResponse)
def add_material_form(request: Request):
    if request.cookies.get("user") != "admin@projuktibid.com":
        return RedirectResponse("/dashboard")

    return templates.TemplateResponse(
        "material_add.html",
        {"request": request}
    )

@app.post("/materials/add")
def add_material(
    name: str = Form(...),
    unit: str = Form(...),
    price: float = Form(...)
):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = get_db()
    cur = conn.cursor()

    # insert material
    cur.execute(
        "INSERT INTO materials (name, unit, current_price, updated_at) VALUES (?, ?, ?, ?)",
        (name, unit, price, now)
    )

    material_id = cur.lastrowid

    # insert history
    cur.execute(
        "INSERT INTO material_price_history (material_id, price, updated_at) VALUES (?, ?, ?)",
        (material_id, price, now)
    )

    conn.commit()
    conn.close()

    return RedirectResponse("/materials/manage", status_code=302)

# ===================== MATERIALS HISTORY =====================
@app.get("/materials/history/{material_id}")
def material_history(material_id: int):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT updated_at, price
        FROM material_price_history
        WHERE material_id=?
        ORDER BY updated_at
    """, (material_id,))

    rows = cur.fetchall()
    conn.close()

    return {
        "labels": [r[0] for r in rows],
        "prices": [r[1] for r in rows]
    }

# ===================== ESTIMATE =====================
# Estimate Hub
from estimate_engine.building.engine import run_estimate

@app.get("/estimate", response_class=HTMLResponse)
def estimate_home(request: Request):
    return templates.TemplateResponse(
        "estimate_index.html",
        {"request": request}
    )

# Building Estimate (GET)
@app.get("/estimate/building", response_class=HTMLResponse)
def building_estimate_form(request: Request):
    user = request.cookies.get("user")
    if not user:
        return RedirectResponse("/login")

    return templates.TemplateResponse(
        "estimate_building.html",
        {"request": request}
    )

# Building Estimate
@app.post("/estimate/building", response_class=HTMLResponse)
def building_estimate_calculate(
    request: Request,
    plot_area: float = Form(...),
    floors: int = Form(...),
    type: str = Form(...),
    rate_cement: float = Form(...),
    rate_rod: float = Form(...),
    rate_sand: float = Form(...),
    rate_brick: float = Form(...)
):
    user = request.cookies.get("user")
    if not user:
        return RedirectResponse("/login")

    inputs = {
        "plot_area": plot_area,
        "floors": floors,
        "type": type,
        "rates": {
            "cement": rate_cement,
            "rod": rate_rod,
            "sand": rate_sand,
            "brick": rate_brick
        }
    }

    result = run_estimate(inputs)

    return templates.TemplateResponse(
        "estimate_building.html",
        {
            "request": request,
            "result": result
        }
    )

#======================== Brick Estimate =========
@app.get("/estimate/brickwork", response_class=HTMLResponse)
def brickwork_form(request: Request):
    return templates.TemplateResponse(
        "estimate_brickwork.html",
        {"request": request}
    )


@app.post("/estimate/brickwork", response_class=HTMLResponse)
def brickwork_calculate(
    request: Request,
    length: float = Form(...),
    height: float = Form(...),
    thickness: int = Form(...),
    rate_brick: float = Form(...),
    rate_mortar: float = Form(120)
):
    result = brickwork_estimate(
        length, height, thickness, rate_brick, rate_mortar
    )

    return templates.TemplateResponse(
        "estimate_brickwork.html",
        {
            "request": request,
            "result": result
        }
    )

# ===================== COLUMN =====================
@app.get("/estimate/column", response_class=HTMLResponse)
def column_form(request: Request):
    return templates.TemplateResponse(
        "estimate_column.html",
        {"request": request}
    )


@app.post("/estimate/column", response_class=HTMLResponse)
def column_calculate(
    request: Request,
    no_of_columns: int = Form(...),
    width: float = Form(...),
    depth: float = Form(...),
    height: float = Form(...),
    steel_percent: float = Form(1),
    rate_cement: float = Form(...),
    rate_rod: float = Form(...),
    rate_sand: float = Form(...),
    rate_aggregate: float = Form(...)
):
    result = rcc_column_estimate(
        no_of_columns,
        width,
        depth,
        height,
        steel_percent,
        rate_cement,
        rate_rod,
        rate_sand,
        rate_aggregate
    )

    return templates.TemplateResponse(
        "estimate_column.html",
        {
            "request": request,
            "result": result
        }
    )
# ===================== ESTIMATE SLAB =====================
@app.get("/estimate/slab", response_class=HTMLResponse)
def slab_form(request: Request):
    return templates.TemplateResponse(
        "estimate_slab.html",
        {"request": request}
    )


@app.post("/estimate/slab", response_class=HTMLResponse)
def slab_calculate(
    request: Request,
    slab_area: float = Form(...),
    thickness: float = Form(...),
    steel_percent: float = Form(1),
    rate_cement: float = Form(...),
    rate_rod: float = Form(...),
    rate_sand: float = Form(...),
    rate_aggregate: float = Form(...)
):
    result = rcc_slab_estimate(
        slab_area,
        thickness,
        steel_percent,
        rate_cement,
        rate_rod,
        rate_sand,
        rate_aggregate
    )

    return templates.TemplateResponse(
        "estimate_slab.html",
        {
            "request": request,
            "result": result
        }
    )

#========== Project and router ====
from projects.routes import router as project_router
app.include_router(project_router)




# আর্কিটেকচারাল রাউটস ইম্পোর্ট
from projects.architectural_routes import router as architectural_router, ArchitecturalRenderer

# ... আপনার বর্তমান কোড ...

# রাউটার রেজিস্টার
app.include_router(project_router)
app.include_router(architectural_router)  # এই লাইন যোগ করুন

# ===================== NEW: FLOOR PLAN GENERATOR =====================

@app.get("/estimate/plan-generate", response_class=HTMLResponse)
async def plan_form(request: Request):
    # ফ্লোর প্ল্যান ইনপুট দেওয়ার ফর্ম
    return """
    <html>
        <head><title>Floor Plan Generator</title></head>
        <body style="font-family: Arial; padding: 50px; background: #f4f4f4;">
            <div style="background: white; padding: 20px; border-radius: 8px; max-width: 400px; margin: auto;">
                <h2>🏠 Professional Floor Plan</h2>
                <form action="/estimate/plan-result" method="post">
                    Plot Width (ft): <br><input type="number" name="width" value="25" style="width:100%; margin-bottom:10px;"><br>
                    Plot Depth (ft): <br><input type="number" name="depth" value="40" style="width:100%; margin-bottom:10px;"><br>
                    <button type="submit" style="background: #27ae60; color: white; border: none; padding: 10px 20px; cursor: pointer; width: 100%;">Generate Layout</button>
                </form>
            </div>
        </body>
    </html>
    """

@app.post("/estimate/plan-result", response_class=HTMLResponse)
async def plan_result(width: float = Form(...), depth: float = Form(...)):
    allocator = SmartAllocator(width, depth)
    rooms = allocator.generate_layout()

    renderer = ArchitecturalRenderer(scale=18)
    svg_html = renderer.render(rooms, width, depth)

    return f"""
    <html>
        <body style="text-align: center; background: #e9ecef; padding-top: 50px;">
            <h1 style="color: #333;">Architectural Draft Plan</h1>
            <div style="background: white; display: inline-block; padding: 20px; border: 1px solid #ccc; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                {svg_html}
            </div>
            <div style="margin-top: 20px;">
                <button onclick="window.print()" style="padding: 10px 20px; cursor:pointer;">Download as PDF / Print</button>
                <a href="/estimate/plan-generate" style="margin-left: 10px;">New Design</a>
            </div>
        </body>
    </html>
    """
# ===================== LOGOUT =====================
@app.get("/logout")
def logout():
    response = RedirectResponse("/login", status_code=302)
    response.delete_cookie("user")
    return response
