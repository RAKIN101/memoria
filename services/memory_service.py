from database import db_connection

ALLOWED_FILTERS = {"year", "category", "location", "tags", "favorites"}

def memory_row(row):
    if row is None:
        return None
    item = dict(row)
    item["tags"] = [tag.strip() for tag in (item.get("tags") or "").split(",") if tag.strip()]
    return item

def authorized_memories(request, authenticated):
    with db_connection() as conn:
        clauses = []
        params = []
        if not authenticated:
            clauses.append("is_private = 0")
        year = request.args.get("year")
        category = request.args.get("category")
        location = request.args.get("location")
        tags = request.args.get("tags")
        if year:
            clauses.append("substr(memory_date,1,4) = ?")
            params.append(year)
        if category:
            clauses.append("category = ?")
            params.append(category)
        if location:
            clauses.append("location LIKE ?")
            params.append("%" + location + "%")
        if tags:
            clauses.append("tags LIKE ?")
            params.append("%" + tags + "%")
        if request.args.get("favorites"):
            clauses.append("is_favorite = 1")
        query = "SELECT * FROM memories"
        if clauses:
            query += " WHERE " + " AND ".join(clauses)
        query += " ORDER BY COALESCE(memory_date, created_at) DESC, id DESC"
        rows = conn.execute(query, params).fetchall()
    return [memory_row(row) for row in rows]
