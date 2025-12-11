import sqlite3
import pandas as pd

conn = sqlite3.connect('mavericks.db')
cursor = conn.cursor()

select_all_df = pd.read_sql_query("SELECT * FROM Team;", conn)
print(select_all_df)

select_specific_df = pd.read_sql_query("SELECT team_name, wins, losses FROM Team;", conn)
print(select_specific_df)

where_clause_df = pd.read_sql_query("SELECT * FROM Team WHERE wins > 20;", conn)
print(where_clause_df)

like_clause_df = pd.read_sql_query("SELECT * FROM Team WHERE team_name LIKE 'M%';", conn)
print(like_clause_df)

min_max_df = pd.read_sql_query("SELECT MIN(points_scored) AS MinPoints, MAX(points_scored) AS MaxPoints FROM Team;", conn)
print(min_max_df)

subquery_df = pd.read_sql_query("""
SELECT team_name, points_scored
FROM Team
WHERE points_scored = (SELECT MAX(points_scored) FROM Team);
""", conn)
print(subquery_df)

conn.close()
