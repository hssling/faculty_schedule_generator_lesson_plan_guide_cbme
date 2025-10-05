import os, re, sys, pandas as pd
from collections import defaultdict
from PIL import Image
import pytesseract, pdfplumber

# Set path to Tesseract executable if needed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def parse_text_lines(lines):
    """Parse schedule data from OCR text lines - look for faculty names and work backwards"""
    rows = []

    # Process each line
    for line in lines:
        line = line.strip().replace("–", "-").replace("—", "-")

        # Skip header lines
        if any(skip in line for skip in ["Shridevi", "Department", "Teaching", "CM.", "NO TOPIC FACULTY"]):
            continue

        # Debug: Show lines with "Dr."
        print(f"Debug line: {line}")

        # Look for lines containing "Dr." (faculty names)
        if "Dr." in line or "Dr " in line:
            print(f"Found Dr. line: {line}")

            parts = line.split("Dr.")

            if len(parts) >= 2:
                # Extract faculty name (after "Dr.")
                faculty_part = parts[1].strip()
                # Clean up faculty name - take first meaningful part before common separators
                faculty = faculty_part.split(" | ")[0].split("| ")[0].strip()
                faculty = faculty.split(" - ")[0].strip()  # Remove suffixes
                faculty = re.sub(r'[^\w\s]', '', faculty).strip()  # Remove special characters

                # Get the part before "Dr." which should contain CM number and topic
                before_dr = parts[0].strip()

                # Look for CM number (like 12.1, 31, etc.)
                cm_match = re.search(r'(\d+(?:\.\d+)?)', before_dr)
                cm_no = cm_match.group(1) if cm_match else ""

                # Everything in before_dr is considered the topic
                topic = before_dr.strip()
                topic = re.sub(r'^\d+(?:\.\d+)?\s*', '', topic)  # Remove CM number from start
                topic = re.sub(r'^[-\s\|]*', '', topic)  # Remove leading dashes/spaces/|
                topic = topic.split('|')[0].strip() if '|' in topic else topic.strip()

                # Determine session type based on context or defaults
                session_type = "SGD"  # default
                if "SGT" in line.upper():
                    session_type = "SGT"
                elif "PANDEMIC" in line.upper():
                    session_type = "PANDEMIC"
                elif "SDL" in line.upper():
                    session_type = "SDL"

                # Skip invalid entries
                if not faculty or len(faculty) < 2:
                    print(f"Skipping invalid faculty: '{faculty}'")
                    continue

                if not topic or len(topic) < 3:
                    print(f"Skipping invalid topic: '{topic}'")
                    continue

                print(f"Extracted: Faculty='{faculty}', CM='{cm_no}', Topic='{topic}', Session='{session_type}'")
                rows.append(["", "", session_type, cm_no, topic, faculty])

    # Remove duplicates while preserving the most complete entries
    seen = set()
    unique_rows = []
    for row in rows:
        key = (row[2], row[3], row[5])  # session_type, cm_no, faculty
        if key not in seen:
            seen.add(key)
            unique_rows.append(row)

    return unique_rows

def extract_from_image(path):
    print(f"🖼️ Extracting from image: {os.path.basename(path)}")
    img = Image.open(path)
    text = pytesseract.image_to_string(img)
    print(f"Debug: OCR Text extracted:\n{text[:500]}...")  # Show first 500 chars for debugging
    return parse_text_lines(text.splitlines())

def extract_from_pdf(path):
    print(f"📄 Extracting from PDF: {os.path.basename(path)}")
    rows=[]
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            tbl = page.extract_table()
            if tbl:
                for r in tbl[1:]:
                    if len(r)>=6: rows.append(r)
            else:
                text = page.extract_text()
                rows.extend(parse_text_lines(text.splitlines()))
    return rows

def generate_excel(rows, output="Faculty_Topic_Schedule.xlsx"):
    if not rows:
        print("⚠️ No data extracted.")
        return
    df = pd.DataFrame(rows, columns=["Date","Time","Session","C.M No","Topic","Faculty"])
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        for fac, grp in df.groupby("Faculty"):
            sheet = re.sub(r"[^\w]","_",fac)[:31]
            sub = grp[["Date","Time","C.M No","Topic","Session"]].copy()
            sub["SLO"], sub["TLM"] = "",""
            sub.to_excel(writer, sheet_name=sheet, index=False)
    print(f"✅ Faculty-wise Excel created: {output}")

def main(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".pdf":
        data = extract_from_pdf(filepath)
    elif ext in [".jpg",".jpeg",".png"]:
        data = extract_from_image(filepath)
    else:
        print("❌ Unsupported file type.")
        return []
    generate_excel(data)
    return data

def batch_process_uploads(uploads_dir="uploads", output_file="All_Schedules.xlsx"):
    """Process all files in the uploads directory"""
    import glob

    all_rows = []

    # Find all image files and CSV files
    image_files = glob.glob(os.path.join(uploads_dir, "*.jpg")) + \
                 glob.glob(os.path.join(uploads_dir, "*.jpeg")) + \
                 glob.glob(os.path.join(uploads_dir, "*.png"))

    csv_files = glob.glob(os.path.join(uploads_dir, "*.csv"))

    print(f"🗂️ Found {len(image_files)} image files and {len(csv_files)} CSV files in {uploads_dir}")

    # Process image files
    for img_file in image_files:
        print(f"\n{'='*50}")
        print(f"🔍 Processing image: {img_file}")
        try:
            rows = main(img_file)  # This returns None, need to capture the data differently
            if rows:
                all_rows.extend(rows)
        except Exception as e:
            print(f"❌ Error processing {img_file}: {e}")
            continue

    # Process CSV files
    for csv_file in csv_files:
        print(f"\n{'='*50}")
        print(f"📊 Processing CSV: {csv_file}")
        try:
            # Read CSV file and add to rows
            df = pd.read_csv(csv_file)
            if not df.empty:
                # Convert DataFrame to list format (assuming similar columns)
                for _, row in df.iterrows():
                    all_rows.append([
                        row.get('Date', ''),
                        row.get('Time', ''),
                        row.get('Session', 'SGD'),
                        row.get('C.M No', ''),
                        row.get('Topic', ''),
                        row.get('Faculty', '')
                    ])
                print(f"✅ Loaded {len(df)} rows from {csv_file}")
        except Exception as e:
            print(f"❌ Error processing {csv_file}: {e}")
            continue

    # Generate final combined Excel
    if all_rows:
        print(f"\n{'='*60}")
        print(f"🎯 Generating comprehensive {output_file}")
        try:
            generate_excel(all_rows, output_file)
            print(f"✅ SUCCESS: Combined {len(all_rows)} schedule entries into {output_file}")
        except Exception as e:
            print(f"❌ Excel generation failed: {e}")
    else:
        print("⚠️ No data extracted from any files!")

    return all_rows

if __name__=="__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Single file: python faculty_schedule_extractor.py <file_path>")
        print("  Batch processing: python faculty_schedule_extractor.py --batch")
        sys.exit(1)

    if sys.argv[1] == "--batch":
        batch_process_uploads()
    else:
        main(sys.argv[1])
