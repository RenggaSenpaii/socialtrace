import html


def export_html_report(
    filename,
    username,
    rows
):

    content = f"""
<!DOCTYPE html>
<html>

<head>

<title>SocialTrace Report</title>

<style>

body {{

    background: #020617;
    color: white;
    font-family: Arial;
    padding: 30px;
}}

h1 {{

    color: #38bdf8;
}}

.card {{

    background: #111827;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 20px;
}}

table {{

    width: 100%;
    border-collapse: collapse;
}}

th, td {{

    border: 1px solid #334155;
    padding: 12px;
    text-align: left;
}}

th {{

    background: #1e293b;
}}

tr:nth-child(even) {{

    background: #0f172a;
}}

.found {{

    color: #22c55e;
    font-weight: bold;
}}

.notfound {{

    color: #ef4444;
    font-weight: bold;
}}

.error {{

    color: #facc15;
    font-weight: bold;
}}

</style>

</head>

<body>

<h1>SocialTrace OSINT Report</h1>

<div class="card">

<p><b>Username:</b> {html.escape(username)}</p>

<table>

<tr>
<th>Platform</th>
<th>Status</th>
<th>Profile URL</th>
</tr>
"""

    for row in rows:

        status_class = row["status"].lower().replace(
            " ",
            ""
        )

        content += f"""

<tr>

<td>{html.escape(row['site'])}</td>

<td class="{status_class}">
{html.escape(row['status'])}
</td>

<td>
<a href="{html.escape(row['profile'])}" target="_blank">
{html.escape(row['profile'])}
</a>
</td>

</tr>
"""

    content += """

</table>

</div>

</body>
</html>
"""

    with open(filename, "w") as file:

        file.write(content)