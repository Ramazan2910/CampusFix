set -e
mkdir -p ../work
python Source/documents.py
soffice -env:UserInstallation=file:///tmp/campusfixdocs --headless --convert-to pdf --outdir . CampusFix_Speaker_Notes.docx ../work/CampusFix_Defense_QA.docx ../work/CampusFix_Demo_Guide.docx
