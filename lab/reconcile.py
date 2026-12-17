def reconcile(conn):
    """Compare example source/target tables with primary keys and nullable amounts."""
    query = """SELECT s.id, CASE WHEN t.id IS NULL THEN 'missing' ELSE 'mismatch' END
               FROM source s LEFT JOIN target t ON s.id=t.id
               WHERE t.id IS NULL OR s.amount IS NOT t.amount
               UNION ALL
               SELECT t.id,'extra' FROM target t LEFT JOIN source s ON t.id=s.id
               WHERE s.id IS NULL ORDER BY 1"""
    return conn.execute(query).fetchall()
