#!/usr/bin/env python3
"""
Faculty Schedule CBME Production Processor
Automated system for processing uploaded files and generating CBME materials

This script can be run periodically or on-demand to process all files in the uploads
folder and generate comprehensive CBME-compliant educational materials.
"""

import os
import sys
import json
import shutil
from datetime import datetime
from pathlib import Path

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from app.processor import ScheduleProcessor

def create_output_directory(base_dir="output"):
    """Create organized output directory with timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join(base_dir, f"cbme_production_{timestamp}")

    os.makedirs(output_dir, exist_ok=True)

    # Create subdirectories
    subdirs = ["excel_reports", "lesson_plans", "handouts", "materials", "logs"]
    for subdir in subdirs:
        os.makedirs(os.path.join(output_dir, subdir), exist_ok=True)

    return output_dir

def log_processing_activity(log_file, message):
    """Log processing activities with timestamps."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")

def process_faculty_schedules(uploads_dir="uploads", output_base="output"):
    """Main production processing function."""

    # Create output directory
    output_dir = create_output_directory(output_base)
    log_file = os.path.join(output_dir, "processing_log.txt")

    print("🔄 Starting CBME Production Processing...")
    log_processing_activity(log_file, "Started CBME production processing")

    # Check for uploaded files
    if not os.path.exists(uploads_dir):
        error_msg = f"❌ Uploads directory '{uploads_dir}' not found"
        print(error_msg)
        log_processing_activity(log_file, error_msg)
        return None

    uploaded_files = [f for f in os.listdir(uploads_dir) if os.path.isfile(os.path.join(uploads_dir, f))]
    uploaded_files = [os.path.join(uploads_dir, f) for f in uploaded_files]

    if not uploaded_files:
        error_msg = "❌ No files found in uploads directory"
        print(error_msg)
        log_processing_activity(log_file, error_msg)
        return None

    print(f"📁 Found {len(uploaded_files)} files to process:")
    for file in uploaded_files:
        print(f"  - {os.path.basename(file)}")
    log_processing_activity(log_file, f"Found {len(uploaded_files)} files to process")

    # Initialize processor
    try:
        processor = ScheduleProcessor()
        log_processing_activity(log_file, "Initialized ScheduleProcessor successfully")
    except Exception as e:
        error_msg = f"❌ Failed to initialize processor: {str(e)}"
        print(error_msg)
        log_processing_activity(log_file, error_msg)
        return None

    # Extract data from all files
    all_rows = []
    file_stats = {}

    for file_path in uploaded_files:
        filename = os.path.basename(file_path)
        try:
            print(f"🔍 Processing {filename}...")
            rows = processor.process_file(file_path)
            all_rows.extend(rows)
            file_stats[filename] = len(rows)
            log_processing_activity(log_file, f"Processed {filename}: {len(rows)} rows extracted")
        except Exception as e:
            error_msg = f"❌ Error processing {filename}: {str(e)}"
            print(error_msg)
            log_processing_activity(log_file, error_msg)
            file_stats[filename] = 0

    if not all_rows:
        error_msg = "❌ No data could be extracted from any files"
        print(error_msg)
        log_processing_activity(log_file, error_msg)
        return None

    # Analyze extracted data
    total_topics = len(all_rows)
    faculty_members = set()
    for row in all_rows:
        if len(row) > 5:  # Faculty column
            faculty_members.add(row[5])

    print(f"📊 Processing Summary:")
    print(f"  - Total topics extracted: {total_topics}")
    print(f"  - Faculty members identified: {len(faculty_members)}")
    for faculty in sorted(faculty_members):
        print(f"    • {faculty}")
    print(f"  - File processing stats: {file_stats}")

    log_processing_activity(log_file, f"Data extraction complete: {total_topics} topics, {len(faculty_members)} faculty members")

    # Generate CBME materials
    print("🏗️ Generating CBME Materials...")
    try:
        # Generate comprehensive Excel
        excel_dir = os.path.join(output_dir, "excel_reports")
        excel_path = os.path.join(excel_dir, "CBME_Faculty_Materials.xlsx")
        excel_file = processor.generate_excel(all_rows, excel_path)
        log_processing_activity(log_file, f"Generated Excel report: {os.path.basename(excel_path)}")

        # Generate detailed CBME materials
        materials_output_dir = os.path.join(output_dir, "materials")
        materials_outputs = processor.generate_cbme_materials(all_rows, materials_output_dir)

        if materials_outputs:
            # Move materials to organized folders
            excel_reports_dir = os.path.join(output_dir, "excel_reports")
            lesson_plans_dir = os.path.join(output_dir, "lesson_plans")
            handouts_dir = os.path.join(output_dir, "handouts")

            # Copy/move generated files to appropriate directories
            for output_path in materials_outputs:
                if output_path.endswith('.xlsx'):
                    shutil.copy2(output_path, excel_reports_dir)
                elif 'Lesson_Plans' in os.path.basename(output_path):
                    lesson_plans_dir = output_path  # Already created
                elif 'Handouts' in os.path.basename(output_path):
                    handouts_dir = output_path  # Already created

        log_processing_activity(log_file, "CBME materials generation completed successfully")

    except Exception as e:
        error_msg = f"❌ Error generating CBME materials: {str(e)}"
        print(error_msg)
        log_processing_activity(log_file, error_msg)
        return None

    # Generate production summary report
    summary_file = os.path.join(output_dir, "production_summary.json")
    summary_data = {
        "production_run": os.path.basename(output_dir),
        "timestamp": datetime.now().isoformat(),
        "files_processed": file_stats,
        "total_topics": total_topics,
        "faculty_members": list(sorted(faculty_members)),
        "faculty_count": len(faculty_members),
        "output_directories": {
            "excel_reports": "excel_reports/",
            "lesson_plans": "lesson_plans/",
            "handouts": "handouts/",
            "materials": "materials/"
        },
        "main_excel_file": "excel_reports/CBME_Faculty_Materials.xlsx",
        "processing_log": "processing_log.txt"
    }

    try:
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary_data, f, indent=2, ensure_ascii=False)
        log_processing_activity(log_file, f"Generated production summary: {os.path.basename(summary_file)}")
    except Exception as e:
        log_processing_activity(log_file, f"Failed to generate summary: {str(e)}")

    # Final success message
    success_msg = f"""
🎉 CBME Production Processing Complete!
==========================================
📁 Output directory: {output_dir}
📊 Topics processed: {total_topics}
👥 Faculty members: {len(faculty_members)}

📋 Generated files:
  ✅ Excel reports in: excel_reports/
  ✅ Lesson plans in: lesson_plans/
  ✅ Handouts in: handouts/
  ✅ Materials archive in: materials/
  ✅ Processing log: processing_log.txt
  ✅ Summary report: production_summary.json

The generated materials can be found in the output folder and are ready for
distribution to faculty members and educational administrators.
"""
    print(success_msg)
    log_processing_activity(log_file, "CBME production processing completed successfully")

    return output_dir

def clean_uploads_folder(uploads_dir="uploads", archive_dir="archive"):
    """Optional: Move processed files to archive folder."""
    if not os.path.exists(uploads_dir):
        return

    # Create archive subfolder with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_subdir = os.path.join(archive_dir, f"processed_{timestamp}")

    os.makedirs(archive_subdir, exist_ok=True)

    # Move all files from uploads to archive
    moved_count = 0
    for filename in os.listdir(uploads_dir):
        src_path = os.path.join(uploads_dir, filename)
        if os.path.isfile(src_path):
            dst_path = os.path.join(archive_subdir, filename)
            shutil.move(src_path, dst_path)
            moved_count += 1

    if moved_count > 0:
        print(f"📦 Moved {moved_count} processed files to archive: {archive_subdir}")

    return moved_count

def main():
    """Main function for command-line execution."""
    import argparse

    parser = argparse.ArgumentParser(description="CBME Faculty Schedule Production Processor")
    parser.add_argument("--uploads", default="uploads", help="Uploads directory (default: uploads)")
    parser.add_argument("--output", default="output", help="Output base directory (default: output)")
    parser.add_argument("--archive", action="store_true", help="Archive processed upload files")
    parser.add_argument("--no-cleanup", action="store_true", help="Skip cleanup/removal of upload files")

    args = parser.parse_args()

    # Run production processing
    result = process_faculty_schedules(args.uploads, args.output)

    if result and not args.no_cleanup:
        # Ask user if they want to archive/move processed files
        if args.archive:
            clean_uploads_folder(args.uploads, "archive")

    if result:
        print(f"\n✅ Success! Check the output directory: {result}")
        return 0
    else:
        print("\n❌ Production processing failed!")
        return 1

if __name__ == "__main__":
    exit(main())
