def build_mongo_query(search_term: str, fields: list[str] | None = None) -> dict:
    """
    Construct a MongoDB query that searches for *search_term* across the specified
    fields.  The search is performed with a case‑insensitive regular expression
    (similar to a "contains" match).

    Parameters
    ----------
    search_term : str
        The user‑supplied search string.  If empty or None an empty query is
        returned, which will match all documents.
    fields : list[str] | None, optional
        List of document field names to search.  If omitted, a sensible default
        set of fields is used.

    Returns
    -------
    dict
        A dictionary that can be passed directly to `collection.find()`.

    Example
    -------
    >>> query = build_mongo_query("python", ["title", "author"])
    >>> query
    {'$or': [{'title': {'$regex': 'python', '$options': 'i'}},
             {'author': {'$regex': 'python', '$options': 'i'}}]}

    If no fields are given, the query searches the following defaults:
    ['name', 'description', 'tags']
    """
    if not search_term:
        return {}

    # Default fields to search if none were supplied
    if fields is None:
        fields = ["name", "description", "tags"]

    regex_clause = {"$regex": search_term, "$options": "i"}
    or_conditions = [{field: regex_clause} for field in fields]

    return {"$or": or_conditions}