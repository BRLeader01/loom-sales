# Loom · Garment sales dashboard

[Open the live demo](https://brleader01.github.io/loom-sales/) · [Download a release](https://github.com/BRLeader01/loom-sales/releases) · [Report a problem](https://github.com/BRLeader01/loom-sales/issues/new)

Check which garment sold best, how much gross profit a month earned and which invoice lines contributed. Loom starts with 192 fictional records. Switch between English and हिन्दी without losing filters.

![Sales overview with demo records](overview.png)

## Try it in a minute

1. Open the demo. With no filters, sales are ₹8,89,079 and gross profit is ₹2,43,359.
2. Click a month in the chart. Choose Denim, or search for an invoice ID. Reset filters to see the year again.
3. Export the matches to CSV or Excel. The Excel workbook has a Sales sheet for re-import and a Summary sheet with totals.

## Run offline

Download the release ZIP, extract it and open index.html in a recent browser. Keep the HTML file on your device. No server, installation or account is required. ExcelJS 4.4.0 is embedded under its MIT license. The source and license are in the first script block. The application logic is in the last script.

<details><summary>मोबाइल पर कैसे इस्तेमाल करें</summary>

हिन्दी चुनें। फ़ाइल गाइड से Excel नमूना डाउनलोड करें। पहली शीट के शीर्षक वैसे ही रखें और नमूने की जगह अपनी बिक्री भरें। फ़ाइल सेव करके Loom में खोलें। महीने के लिए चार्ट की किसी पट्टी पर टैप करें। सभी महीने देखने के लिए फ़िल्टर हटाएँ।

<img src="mobile.png" width="320" alt="बिक्री का हिसाब">

</details>

## Import Excel or CSV

Use a trusted .xlsx workbook with plain values in the first sheet. Use Excel dates or YYYY-MM-DD. Keep invoice IDs as text to preserve leading zeros. Paste formula results as values. For CSV, save as UTF-8 with commas. Use one row per invoice item. Repeated rows count again. Keep these six headers in order in both languages.

```csv
Date,Invoice,Product,Qty,Cost,Price
2026-12-01,INV01,Shirt,5,250,350
```

The example produces ₹1,750 in sales, ₹500 in gross profit and 28.6% gross margin. Cost and Price are per piece in INR, excluding tax. Margin uses total gross profit divided by total sales. Zero sales gives an undefined margin. This tool excludes returns, taxes, overheads and inventory movements.

- Limit of 10,000 rows and 3 MB per import. Split larger exports before importing them again. Large compressed workbooks may exhaust browser memory. Qty is a positive integer up to 99,999. Amounts allow seven whole digits and two decimal places without thousands separators.
- Invoice and product labels are limited to 100 characters. Avoid control characters and initial =, +, - or @. Quote labels containing commas.
- Only dates with transactions appear. The table shows up to 250 matches, rankings show ten products and exports include all matching input rows.
- Imports replace the view. Reloading clears imported data. Calculations run inside the browser. The feedback link opens a public GitHub page. Keep original files and never commit shop data to a public repo.

## Development

Run `node checks.cjs` for offline logic checks. For browser tests install Python Playwright and Chromium with `python -m pip install playwright` and `python -m playwright install chromium`, then run `python test.py`. CHROMIUM_PATH can point to a local Chromium executable.

See [contribution guidelines](CONTRIBUTING.md). Loom was built with AI assistance. All demo data is fictional.

## License

Apache License 2.0. See LICENSE.
