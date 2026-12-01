# Dán vào trong hàm init_db() cùng các lệnh CREATE TABLE khác
cursor.execute("""
CREATE TABLE IF NOT EXISTS SENSOR_EVENTS (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    node_id TEXT NOT NULL,
    event_id TEXT UNIQUE NOT NULL,
    sensor_id TEXT NOT NULL,
    sequence_no INTEGER,
    observed_at TEXT,
    received_at TEXT NOT NULL,
    state TEXT NOT NULL,
    weight_g REAL,
    firmware_version TEXT
)
""")