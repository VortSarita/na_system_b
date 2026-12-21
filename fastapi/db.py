
import asyncpg

PROTOCOL = "postgresql"
USERNAME = "admin"
PASSWORD = "12345"
HOST = "postgresql"
PORT = 5432
DATABASE = "database"

POSTGRESQL_URI = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"


# create a table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(username, password):
    sql = """
    INSERT INTO users (username, password)
    VALUES ($1, $2)
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        await conn.execute(sql, username, password)
    finally:
        await conn.close()


async def read_user():
    sql = """
    SELECT * FROM users
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        result = await conn.fetch(sql)
        return [dict(row) for row in result]
    finally:
        await conn.close()


async def update_user(id, username, new_password):
    sql = """
    UPDATE users
    SET username = $1, password = $2
    WHERE id = $3
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        await conn.execute(sql, username, new_password, id)
    finally:
        await conn.close()


async def delete_user(id):
    sql = """
    DELETE FROM users
    WHERE id = $1
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        await conn.execute(sql, id)
    finally:
        await conn.close()

async def sign_up(username, password):
    # Check if the username already exists
    sql = f"""
    INSET INTO users (username, password)
    VALUES ('{username}', '{password}')
    """
    conn = await asyncpg.connect(POSTGRESQL_URI)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()
    async def sign_in():
        ...

if __name__ == "__main__":
    import asyncio
    asyncio.run(create_table())
    print("success")
