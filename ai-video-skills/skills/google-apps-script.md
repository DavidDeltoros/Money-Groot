# Google Apps Script - Skill Guide

## What it is
Google Apps Script lets you programmatically control Google Docs, Sheets, Slides, etc. from INSIDE the document itself — no API keys, no OAuth setup needed. The document's owner is already authenticated.

## When to use it
- Create/format tables in Google Docs (clipboard paste STRIPS table formatting)
- Batch edit Google Sheets cells
- Any time you need to modify a Google Doc/Sheet programmatically
- When Google Docs API returns 401 (no OAuth token available)

## How to access it
1. Open the Google Doc/Sheet in browser
2. **Extensions > Apps Script** — opens script editor in a new tab
3. Write your function, click Run
4. First run requires authorization (one-time per project)

## Authorization flow (first run only)
1. Click **Run** → "Authorization required" dialog appears
2. Click **Review permissions**
3. OAuth warning page opens → click **Advanced**
4. Click **"Go to [project name] (unsafe)"**
5. Click **Allow**
6. Script executes with full document access

After first auth, subsequent runs need no approval.

## Key functions for Google Docs

### Document access
```javascript
var doc = DocumentApp.openById('DOC_ID_HERE');
var body = doc.getBody();
```

### Clear document
```javascript
body.clear();
```

### Add title
```javascript
var title = body.appendParagraph('My Title');
title.setHeading(DocumentApp.ParagraphHeading.HEADING1);
title.setAlignment(DocumentApp.HorizontalAlignment.CENTER);
```

### Create a table from array
```javascript
// Each inner array = one row, each string = one cell
var data = [
  ['Header 1', 'Header 2', 'Header 3'],
  ['Row 1 Col 1', 'Row 1 Col 2', ''],
  ['Row 2 Col 1', 'Row 2 Col 2', '']
];
var table = body.appendTable(data);
```

### Style table cells
```javascript
// Header row styling
var headerRow = table.getRow(0);
for (var c = 0; c < 3; c++) {
  var cell = headerRow.getCell(c);
  cell.setBackgroundColor('#1a1a2e');     // dark background
  var text = cell.editAsText();
  text.setBold(true);
  text.setForegroundColor('#ffffff');      // white text
  text.setFontSize(11);
}
```

### Bold first line of a cell
```javascript
var cell = table.getRow(1).getCell(1);
var text = cell.editAsText();
var fullText = text.getText();
var firstNewline = fullText.indexOf('\n');
if (firstNewline > 0) {
  text.setBold(0, firstNewline - 1, true);
}
```

### Set column widths
```javascript
for (var r = 0; r < table.getNumRows(); r++) {
  table.getRow(r).getCell(0).setWidth(25);   // narrow (#)
  table.getRow(r).getCell(1).setWidth(330);  // main content
  table.getRow(r).getCell(2).setWidth(175);  // notes column — must be wide enough to show full header
}
```

### Alternating row colors
```javascript
for (var r = 1; r < table.getNumRows(); r++) {
  if (r % 2 === 0) {
    for (var c = 0; c < 3; c++) {
      table.getRow(r).getCell(c).setBackgroundColor('#f5f5f5');
    }
  }
}
```

### Save
```javascript
doc.saveAndClose();
```

## Browser automation approach
```python
# 1. Open doc, go to Extensions > Apps Script
# 2. Paste script code via clipboard (Ctrl+A, Ctrl+V)
# 3. Save (Ctrl+S)
# 4. Click Run button
# 5. Handle auth flow if first time
# 6. Reload doc to see changes
```

## Common mistakes
- **Column widths too wide** — Google Docs page is ~530pt wide. If columns exceed that, rightmost column gets cut off. Always check total width fits the page.
- **Don't give script column 400pt** — it pushes the notes column off screen. Use 330/175 split instead.

## What DOESN'T work for Google Docs tables
- HTML clipboard paste (Ctrl+V) → strips table formatting, pastes as plain text
- CF_HTML Windows clipboard format → same result
- Google Docs API without OAuth token → 401 error
- Insert > Table menu via browser automation → grid picker selectors are unreliable

## Tested: 2026-04-14 | Status: Verified working
