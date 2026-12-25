# Loom — offline garment sales dashboard

Open index.html in a modern browser. No server, account or build is needed. This AI-assisted prototype starts with 192 fictional sales lines. No customer data is included. Use the filters to explore a month or a product, search invoice IDs, then export the matching source rows.

## Import a CSV

Download the sample from the help panel. Replace the rows with your own data and save as UTF-8 comma-separated CSV. Use one row per invoice item. Repeated rows count again. Use this header order.

```csv
Date,Invoice,Product,Qty,Cost,Price
2026-12-01,INV01,Shirt,5,250,350
```

The example produces ₹1,750 in sales, ₹500 in gross profit and 28.6% gross margin. Cost and Price are per piece in INR, excluding tax. Margin uses total gross profit divided by total sales. Zero sales gives an undefined margin. This tool excludes returns, taxes, overheads and inventory movements.

- Limit of 10,000 rows and 3 MB. Qty is a positive integer up to 99,999. Amounts allow seven whole digits and two decimal places without thousands separators.
- Invoice and product labels are limited to 100 characters. Avoid control characters and initial =, +, - or @. Quote labels containing commas.
- Only dates with transactions appear. The table shows up to 250 matches, rankings show ten products and exports include all matching input rows.
- Imports replace the view. Reloading clears imported data. The app makes no network requests. Keep original files and never commit shop data to a public repo.

## Development

Run `node checks.cjs` for offline logic checks. For browser tests install Python Playwright and Chromium with `python -m pip install playwright` and `python -m playwright install chromium`, then run `python test.py`. CHROMIUM_PATH can point to a local Chromium executable.

Use fictional examples in bug reports. Include the browser, steps, expected totals and actual totals. For changes, add a test and keep the app usable offline.

## License

Apache License 2.0. See LICENSE.
