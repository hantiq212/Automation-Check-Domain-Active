from playwright.sync_api import sync_playwright
import pandas as pd
from openpyxl.styles import PatternFill
from datetime import datetime

HTTP_MESSAGES = {
    200: "OK",
    201: "Created",
    202: "Accepted",
    204: "No Content",

    301: "Moved Permanently",
    302: "Found",
    303: "See Other",
    307: "Temporary Redirect",
    308: "Permanent Redirect",

    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    408: "Request Timeout",
    429: "Too Many Requests",

    500: "Internal Server Error",
    501: "Not Implemented",
    502: "Bad Gateway",
    503: "Service Unavailable",
    504: "Gateway Timeout",
}


def classify_status(code):
    if code is None:
        return "CONNECTION ERROR"

    if 200 <= code <= 299:
        return "UP"

    if 300 <= code <= 399:
        return "REDIRECT"

    if 400 <= code <= 499:
        return "CLIENT ERROR"

    if 500 <= code <= 599:
        return "SERVER ERROR"

    return "UNKNOWN"


def auto_width(ws):
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except:
                pass

        ws.column_dimensions[column_letter].width = max_length + 5


def color_rows(ws):
    fills = {
        "UP": PatternFill(
            start_color="C6EFCE",
            end_color="C6EFCE",
            fill_type="solid"
        ),
        "REDIRECT": PatternFill(
            start_color="FFEB9C",
            end_color="FFEB9C",
            fill_type="solid"
        ),
        "CLIENT ERROR": PatternFill(
            start_color="FFC7CE",
            end_color="FFC7CE",
            fill_type="solid"
        ),
        "SERVER ERROR": PatternFill(
            start_color="FF6666",
            end_color="FF6666",
            fill_type="solid"
        ),
        "CONNECTION ERROR": PatternFill(
            start_color="D9D9D9",
            end_color="D9D9D9",
            fill_type="solid"
        ),
    }

    for row in ws.iter_rows(min_row=2):
        status = row[1].value

        if status in fills:
            for cell in row:
                cell.fill = fills[status]


hasil = []

with open("domain.txt", "r") as f:
    domains = [
        line.strip()
        for line in f
        if line.strip()
    ]

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=True
    )

    for index, domain in enumerate(domains, start=1):

        url = domain

        if not url.startswith(("http://", "https://")):
            url = f"https://{url}"

        print(
            f"[{index}/{len(domains)}] Checking {url}"
        )

        try:

            page = browser.new_page()

            response = page.goto(
                url,
                timeout=20000,
                wait_until="domcontentloaded"
            )

            http_code = None
            final_url = page.url
            title = page.title()

            if response:
                http_code = response.status

            status = classify_status(http_code)

            hasil.append({
                "Domain": domain,
                "Status": status,
                "HTTP Code": http_code,
                "Description": HTTP_MESSAGES.get(
                    http_code,
                    ""
                ),
                "Final URL": final_url,
                "Page Title": title,
                "Checked At": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            })

            page.close()

        except Exception as e:

            hasil.append({
                "Domain": domain,
                "Status": "CONNECTION ERROR",
                "HTTP Code": "",
                "Description": str(e),
                "Final URL": "",
                "Page Title": "",
                "Checked At": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            })

    browser.close()

timestamp = datetime.now().strftime(
    "%Y%m%d_%H%M%S"
)

output_file = (
    f"hasil_cek_domain_{timestamp}.xlsx"
)

df = pd.DataFrame(hasil)

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Domain Check",
        index=False
    )

    ws = writer.book["Domain Check"]

    auto_width(ws)
    color_rows(ws)

print("\n===================================")
print("SELESAI")
print(f"Output : {output_file}")
print("===================================")
