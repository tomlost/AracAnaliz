from pathlib import Path
import sqlite3

from models.listing import Listing


class Database:
    """SQLite veritabanı işlemleri."""

    def __init__(self):

        base_dir = Path(__file__).resolve().parent.parent

        data_dir = base_dir / "data"
        data_dir.mkdir(exist_ok=True)

        db_file = data_dir / "cars.db"

        self.conn = sqlite3.connect(db_file)
        self.conn.row_factory = sqlite3.Row

        self.cursor = self.conn.cursor()

        self.create_tables()
        self.migrate()

    def create_tables(self):

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS listings (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                title TEXT NOT NULL,
                price INTEGER NOT NULL,
                url TEXT NOT NULL UNIQUE,

                listing_id TEXT,

                brand TEXT,
                model TEXT,
                package TEXT,

                year INTEGER,
                km INTEGER,

                fuel TEXT,
                transmission TEXT,
                traction TEXT,

                engine TEXT,
                engine_power TEXT,

                city TEXT,
                district TEXT,

                damage_record TEXT,
                tramer INTEGER,

                paint_count INTEGER,
                changed_count INTEGER,

                seller TEXT,
                description TEXT,

                expected_price INTEGER,
                score REAL,
                duplicate_score REAL,

                created_at TEXT
            )
            """
        )

        self.conn.commit()

    def migrate(self):

        self.cursor.execute("PRAGMA table_info(listings)")

        columns = {
            row["name"]
            for row in self.cursor.fetchall()
        }

        wanted = {
            "listing_id": "TEXT",
            "brand": "TEXT",
            "model": "TEXT",
            "package": "TEXT",
            "year": "INTEGER",
            "km": "INTEGER",
            "fuel": "TEXT",
            "transmission": "TEXT",
            "traction": "TEXT",
            "engine": "TEXT",
            "engine_power": "TEXT",
            "city": "TEXT",
            "district": "TEXT",
            "damage_record": "TEXT",
            "tramer": "INTEGER",
            "paint_count": "INTEGER",
            "changed_count": "INTEGER",
            "seller": "TEXT",
            "description": "TEXT",
            "expected_price": "INTEGER",
            "score": "REAL",
            "duplicate_score": "REAL",
            "created_at": "TEXT",
        }

        for column, column_type in wanted.items():

            if column not in columns:

                self.cursor.execute(
                    f"""
                    ALTER TABLE listings
                    ADD COLUMN {column} {column_type}
                    """
                )

        self.conn.commit()

    def save_listings(self, listings: list[Listing]):

        rows = [
            (
                listing.title,
                listing.price,
                listing.url,
                listing.listing_id,
                listing.brand,
                listing.model,
                listing.package,
                listing.year,
                listing.km,
                listing.fuel,
                listing.transmission,
                listing.traction,
                listing.engine,
                listing.engine_power,
                listing.city,
                listing.district,
                listing.damage_record,
                listing.tramer,
                listing.paint_count,
                listing.changed_count,
                listing.seller,
                listing.description,
                listing.expected_price,
                listing.score,
                listing.duplicate_score,
                listing.created_at.isoformat(),
            )
            for listing in listings
        ]

        self.cursor.executemany(
            """
            INSERT INTO listings
            (
                title,
                price,
                url,
                listing_id,
                brand,
                model,
                package,
                year,
                km,
                fuel,
                transmission,
                traction,
                engine,
                engine_power,
                city,
                district,
                damage_record,
                tramer,
                paint_count,
                changed_count,
                seller,
                description,
                expected_price,
                score,
                duplicate_score,
                created_at
            )
            VALUES
            (
                ?,?,?,?,?,?,
                ?,?,?,?,?,?,
                ?,?,?,?,?,?,
                ?,?,?,?,?,?,
                ?,?
            )
            ON CONFLICT(url)
            DO UPDATE SET

                listing_id      = excluded.listing_id,
                brand           = excluded.brand,
                model           = excluded.model,
                package         = excluded.package,
                year            = excluded.year,
                km              = excluded.km,
                fuel            = excluded.fuel,
                transmission    = excluded.transmission,
                traction        = excluded.traction,
                engine          = excluded.engine,
                engine_power    = excluded.engine_power,
                city            = excluded.city,
                district        = excluded.district,
                damage_record   = excluded.damage_record,
                tramer          = excluded.tramer,
                paint_count     = excluded.paint_count,
                changed_count   = excluded.changed_count,
                seller          = excluded.seller,
                description     = excluded.description,
                expected_price  = excluded.expected_price,
                score           = excluded.score,
                duplicate_score = excluded.duplicate_score
            """,
            rows,
        )

        self.conn.commit()

    def exists(self, url: str) -> bool:

        self.cursor.execute(
            """
            SELECT 1
            FROM listings
            WHERE url = ?
            LIMIT 1
            """,
            (url,),
        )

        return self.cursor.fetchone() is not None

    def count(self) -> int:

        self.cursor.execute(
            """
            SELECT COUNT(*) AS total
            FROM listings
            """
        )

        row = self.cursor.fetchone()

        return row["total"]

    def close(self):

        self.conn.close()